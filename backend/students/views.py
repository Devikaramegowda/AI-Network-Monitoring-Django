from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.views.decorators.csrf import ensure_csrf_cookie
from datetime import timedelta

from .forms import StudentLoginForm, StudentRegistrationForm
from .models import Student, Exam, Question, ExamAttempt, Answer


def get_client_ip(request):
    x_forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded:
        return x_forwarded.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR','127.0.0.1')


@ensure_csrf_cookie
def student_login(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = StudentLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user:
                if user.is_staff or user.is_superuser:
                    messages.error(request, 'Invalid credentials')
                else:
                    login(request, user)
                    student, created = Student.objects.get_or_create(user=user, defaults={'student_id':user.username,'department':'Not Set'})
                    student.ip_address = get_client_ip(request)
                    student.is_online = True
                    student.disconnected_by_admin = False
                    student.login_time = timezone.now()
                    student.last_active = timezone.now()
                    student.save()
                    if not request.session.session_key:
                        request.session.save()
                    from network_sim.models import ActiveConnection
                    ActiveConnection.objects.create(student=student, session_key=request.session.session_key or '', ip_address=get_client_ip(request))
                    messages.success(request, 'Logged in')
                    return redirect('dashboard')
            else:
                messages.error(request, 'Invalid credentials')
    else:
        form = StudentLoginForm()
    return render(request, 'students/login.html', {'form':form})


def student_register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful')
            return redirect('login')
    else:
        form = StudentRegistrationForm()
    return render(request, 'students/register.html', {'form':form})


def student_logout(request):
    if request.user.is_authenticated and hasattr(request.user, 'student_profile'):
        try:
            student = request.user.student_profile
            student.is_online = False
            student.save(update_fields=['is_online'])
            from network_sim.models import ActiveConnection
            ActiveConnection.objects.filter(student=student, is_active=True).update(is_active=False)
        except Exception:
            pass
    logout(request)
    messages.success(request, 'Logged out')
    return redirect('login')

@login_required
def student_dashboard(request):
    student, _ = Student.objects.get_or_create(user=request.user, defaults={'student_id':request.user.username,'department':'Not Set'})
    
    # Check if admin has disconnected this student
    if student.disconnected_by_admin:
        student.is_online = False
        student.save(update_fields=['is_online'])
        logout(request)
        messages.warning(request, '⚠️ Your connection has been terminated by the administrator. Server is not available.')
        return redirect('login')
    
    # Ensure there's an active connection, create one if missing
    from network_sim.models import ActiveConnection
    active_conn = ActiveConnection.objects.filter(student=student, is_active=True).first()
    if not active_conn:
        if not request.session.session_key:
            request.session.save()
        ActiveConnection.objects.create(student=student, session_key=request.session.session_key or '', ip_address=get_client_ip(request))

    exams = Exam.objects.filter(is_active=True)
    from network_sim.simulator import NetworkSimulator
    network_status = NetworkSimulator.get_status()
    attempts = ExamAttempt.objects.filter(student=student).order_by('-started_at')
    return render(request, 'students/dashboard.html', {'student':student,'exams':exams,'network_status':network_status,'attempts':attempts})

@login_required
def start_exam(request, exam_id):
    if request.method != 'POST':
        return redirect('dashboard')
    exam = get_object_or_404(Exam, id=exam_id)
    student = request.user.student_profile
    existing = ExamAttempt.objects.filter(student=student, exam=exam, status='IN_PROGRESS').first()
    if existing:
        return redirect('exam_page', attempt_id=existing.id)
    attempt = ExamAttempt.objects.create(student=student, exam=exam, total_marks=exam.total_marks)
    return redirect('exam_page', attempt_id=attempt.id)

@login_required
def exam_page(request, attempt_id):
    attempt = get_object_or_404(ExamAttempt, id=attempt_id)
    if attempt.student.user != request.user:
        messages.error(request, 'Access denied')
        return redirect('dashboard')
    if attempt.status != 'IN_PROGRESS':
        return redirect('exam_result', attempt_id=attempt.id)
    questions = attempt.exam.questions.all()
    duration_minutes = max(attempt.exam.duration_minutes, 60)
    exam_end = attempt.started_at + timedelta(minutes=duration_minutes)
    remaining = (exam_end - timezone.now()).total_seconds()
    if remaining <= 0:
        attempt.status='COMPLETED'
        attempt.completed_at = timezone.now()
        attempt.save(update_fields=['status','completed_at'])
        return redirect('exam_result', attempt_id=attempt.id)
    from network_sim.simulator import NetworkSimulator
    network_status = NetworkSimulator.get_status()
    answered = {a.question_id: a.selected_answer for a in attempt.answers.all()}
    return render(request, 'students/exam.html', {'exam':attempt.exam,'questions':questions,'attempt':attempt,'network_status':network_status,'time_remaining':int(max(0,remaining)),'answered':answered})

@login_required
def submit_exam(request, attempt_id):
    if request.method != 'POST':
        return redirect('dashboard')
    attempt = get_object_or_404(ExamAttempt, id=attempt_id)
    if attempt.student.user != request.user:
        messages.error(request, 'Access denied')
        return redirect('dashboard')
    if attempt.status == 'COMPLETED':
        return redirect('exam_result', attempt_id=attempt.id)
    total_score = 0
    for q in attempt.exam.questions.all():
        selected = request.POST.get(f'question_{q.id}')
        if selected:
            is_correct = (selected == q.correct_answer)
            Answer.objects.update_or_create(attempt=attempt, question=q, defaults={'selected_answer':selected,'is_correct':is_correct})
            if is_correct:
                total_score += q.marks
    attempt.score = total_score
    attempt.status = 'COMPLETED'
    attempt.completed_at = timezone.now()
    attempt.save(update_fields=['score','status','completed_at'])
    messages.success(request, 'Exam submitted')
    return redirect('exam_result', attempt_id=attempt.id)

@login_required
def exam_result(request, attempt_id):
    attempt = get_object_or_404(ExamAttempt.objects.select_related('student','exam'), id=attempt_id)
    if attempt.student.user != request.user:
        messages.error(request, 'Access denied')
        return redirect('dashboard')
    answers = attempt.answers.select_related('question').all()
    from network_sim.models import NetworkEvent
    end_time = attempt.completed_at or timezone.now()
    events = NetworkEvent.objects.filter(timestamp__gte=attempt.started_at, timestamp__lte=end_time)
    percentage = round((attempt.score/attempt.total_marks)*100,1) if attempt.total_marks>0 else 0
    return render(request, 'students/result.html', {'attempt':attempt,'answers':answers,'network_events':events,'percentage':percentage})
