from django.contrib import messages
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.utils import timezone
from datetime import timedelta

class ConnectionTrackingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        try:
            if request.user.is_authenticated and hasattr(request.user, 'student_profile'):
                from network_sim.models import ActiveConnection
                from network_sim.simulator import NetworkSimulator
                if request.user.is_staff or request.user.is_superuser:
                    return self.get_response(request)

                student = request.user.student_profile

                if student.disconnected_by_admin:
                    student.is_online = False
                    student.save(update_fields=['is_online'])
                    logout(request)
                    messages.warning(request, '⚠️ Your connection has been terminated by the administrator. Server is not available.')
                    return redirect('login')

                active_conn = ActiveConnection.objects.filter(student=student, is_active=True).first()
                if not active_conn:
                    student.is_online = False
                    student.save(update_fields=['is_online'])
                    logout(request)
                    messages.warning(request, '⚠️ Your connection has been terminated by the administrator. Server is not available.')
                    return redirect('login')

                active_conn.last_activity = timezone.now()
                active_conn.ip_address = self._get_ip(request)
                active_conn.save(update_fields=['last_activity','ip_address'])
                student.last_active = timezone.now()
                student.ip_address = self._get_ip(request)
                student.save(update_fields=['last_active','ip_address'])
                NetworkSimulator.check_and_simulate(student)
        except Exception:
            pass

        response = self.get_response(request)
        return response

    def _get_ip(self, request):
        x_forwarded = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded:
            return x_forwarded.split(',')[0].strip()
        return request.META.get('REMOTE_ADDR','127.0.0.1')
