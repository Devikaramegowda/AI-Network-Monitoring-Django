from django.http import JsonResponse
from .simulator import NetworkSimulator
from django.views.decorators.http import require_POST, require_http_methods
from django.contrib.auth.decorators import login_required
from django.utils import timezone


def network_status(request):
    """Public API returning the current simulated network status."""
    status = NetworkSimulator.get_status()
    return JsonResponse(status)


@login_required
@require_POST
def activity_log(request):
    """
    Track actual user activity (page requests, exam interactions, etc).
    Different from heartbeat - only sent when user actively does something.
    
    Updates:
    - last_activity timestamp in ClientNodeStatus
    - used to determine ACTIVE vs INACTIVE status
    """
    try:
        from network_sim.models import ClientNodeStatus
        
        now = timezone.now()
        if hasattr(request.user, 'student_profile'):
            student = request.user.student_profile
            node_status, created = ClientNodeStatus.objects.get_or_create(student=student)
            node_status.last_activity = now
            # Keep IP updated
            if student.ip_address:
                node_status.ip_address = student.ip_address
            node_status.save(update_fields=['last_activity', 'ip_address'])
            
            return JsonResponse({
                'success': True,
                'timestamp': now.isoformat()
            })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)
    
    return JsonResponse({'success': False}, status=400)



@login_required
@require_POST
def heartbeat(request):
    """
    Lightweight endpoint students can POST to keep their connection alive.
    
    Tracks:
    1. last_activity in ActiveConnection (session heartbeat)
    2. last_heartbeat in ClientNodeStatus (client node monitoring)
    3. last_activity in ClientNodeStatus (from heartbeat)
    
    Used to differentiate:
    - ACTIVE: Recent heartbeat + activity
    - INACTIVE: Heartbeat received but no interaction activity
    - NODE_FAILURE: No heartbeat received beyond timeout
    """
    try:
        from network_sim.models import ActiveConnection, ClientNodeStatus
        from students.models import Student
        
        now = timezone.now()
        session_key = request.session.session_key or ''
        conn = None
        
        # Find ActiveConnection by session or student
        if session_key:
            conn = ActiveConnection.objects.filter(session_key=session_key, is_active=True).first()
        if not conn and hasattr(request.user, 'student_profile'):
            conn = ActiveConnection.objects.filter(student=request.user.student_profile, is_active=True).first()
        
        if conn:
            # Update ActiveConnection last_activity
            conn.last_activity = now
            conn.save(update_fields=['last_activity'])
            
            # Also update ClientNodeStatus with heartbeat tracking
            if hasattr(request.user, 'student_profile'):
                student = request.user.student_profile
                node_status, created = ClientNodeStatus.objects.get_or_create(student=student)
                node_status.last_heartbeat = now
                node_status.last_activity = now
                node_status.ip_address = conn.ip_address
                node_status.save(update_fields=['last_heartbeat', 'last_activity', 'ip_address'])
            
            return JsonResponse({
                'success': True,
                'updated': True,
                'timestamp': now.isoformat()
            })
    except Exception as e:
        return JsonResponse({'success': False, 'error': str(e)}, status=400)
    
    return JsonResponse({'success': False}, status=400)
