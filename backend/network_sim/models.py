from django.db import models
from django.conf import settings

class ServerNode(models.Model):
    name = models.CharField(max_length=50)
    ip_address = models.GenericIPAddressField()
    is_healthy = models.BooleanField(default=True)
    current_load = models.IntegerField(default=0)
    max_capacity = models.IntegerField(default=5)
    last_health_check = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.name} ({'Healthy' if self.is_healthy else 'Down'})"

class ActiveConnection(models.Model):
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE, related_name='connections')
    session_key = models.CharField(max_length=40, blank=True)
    ip_address = models.GenericIPAddressField()
    connected_at = models.DateTimeField(auto_now_add=True)
    last_activity = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    server_node = models.ForeignKey('ServerNode', on_delete=models.SET_NULL, null=True, blank=True, related_name='connections')
    def __str__(self):
        return f"{self.student} @ {self.ip_address}"

class NetworkEvent(models.Model):
    EVENT_TYPES = [('CONGESTION','Network Congestion'),('NODE_FAILURE','Node Failure'),('IP_CONFLICT','IP Address Conflict'),('PACKET_LOSS','Packet Loss'),('LOOPING','Network Looping'),('RECOVERY','Recovery')]
    SEVERITY_CHOICES = [('LOW','Low'),('MEDIUM','Medium'),('HIGH','High'),('CRITICAL','Critical')]
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES)
    affected_student = models.ForeignKey('students.Student', on_delete=models.CASCADE, null=True, blank=True, related_name='network_events')
    affected_node = models.ForeignKey(ServerNode, on_delete=models.SET_NULL, null=True, blank=True)
    description = models.TextField()
    severity = models.CharField(max_length=10, choices=SEVERITY_CHOICES, default='MEDIUM')
    timestamp = models.DateTimeField(auto_now_add=True)
    resolved = models.BooleanField(default=False)
    resolved_at = models.DateTimeField(null=True, blank=True)
    class Meta:
        ordering = ['-timestamp']
    def __str__(self):
        return f"{self.get_event_type_display()} - {self.timestamp.strftime('%H:%M:%S')}"

class RequestLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    path = models.CharField(max_length=255)
    method = models.CharField(max_length=10)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    status_code = models.PositiveSmallIntegerField(null=True, blank=True)
    server_port = models.CharField(max_length=10, blank=True)
    is_authenticated = models.BooleanField(default=False)
    is_login_attempt = models.BooleanField(default=False)
    login_success = models.BooleanField(null=True, blank=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"{self.timestamp.isoformat()} {self.method} {self.path} {self.status_code}"

class TrafficLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    active_connections = models.IntegerField(default=0)
    bandwidth_usage = models.FloatField(default=0)
    packet_count = models.IntegerField(default=0)
    latency_ms = models.FloatField(default=0)
    class Meta:
        ordering = ['-timestamp']
    def __str__(self):
        return f"Traffic @ {self.timestamp.strftime('%H:%M:%S')}"

class ClientNodeStatus(models.Model):
    """Track client node status for failure detection"""
    STATUS_CHOICES = [('ACTIVE', 'Active'), ('INACTIVE', 'Inactive'), ('NODE_FAILURE', 'Node Failure')]
    student = models.OneToOneField('students.Student', on_delete=models.CASCADE, related_name='node_status')
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    last_activity = models.DateTimeField(null=True, blank=True)
    last_heartbeat = models.DateTimeField(null=True, blank=True, help_text="Last heartbeat received from client")
    connected_at = models.DateTimeField(null=True, blank=True)
    failure_detected_at = models.DateTimeField(null=True, blank=True)
    activity_timeout_seconds = models.IntegerField(default=60)
    heartbeat_timeout_seconds = models.IntegerField(default=30, help_text="Timeout for heartbeat detection")
    record_created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-last_activity']
    
    def __str__(self):
        return f"{self.student.user.username} - {self.status}"
