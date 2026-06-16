from django.contrib import admin
from django.urls import path, include
from network_sim import views as network_views
from admin_panel import network_api_views as admin_network_api_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('students.urls')),
    path('admin-panel/', include(('admin_panel.urls','admin_panel'), namespace='admin_panel')),
    path('api/network_status/', network_views.network_status, name='api_network_status'),
    path('api/heartbeat/', network_views.heartbeat, name='api_heartbeat'),
    path('api/activity/', network_views.activity_log, name='api_activity_log'),
    path('health/', admin_network_api_views.health_check, name='health_check'),
]
