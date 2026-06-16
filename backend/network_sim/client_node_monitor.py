"""
Client Node Failure Monitoring System
Tracks activity from multiple sources and detects node failures
Uses real activity data: login requests, exam activity, page requests, submissions
"""
from django.utils import timezone
from datetime import timedelta
from django.db.models import Q, Max
from network_sim.models import ClientNodeStatus, RequestLog, ActiveConnection
from students.models import Student, ExamAttempt


class ClientNodeMonitor:
    """Monitor client node activity and detect failures"""
    
    # Default timeout in seconds (configurable per node)
    DEFAULT_ACTIVITY_TIMEOUT = 60
    
    @staticmethod
    def get_client_activity_sources(student, timeframe_seconds=300):
        """
        Gather all activity sources for a client node.
        Returns the most recent activity timestamp from all sources.
        Sources checked:
        1. RequestLog - page requests
        2. ExamAttempt - exam submissions
        3. ActiveConnection - direct connection activity
        """
        now = timezone.now()
        window_start = now - timedelta(seconds=timeframe_seconds)
        latest_activity = None
        activities = {
            'request_logs': [],
            'exam_activity': [],
            'connection_activity': None,
            'last_activity': None,
            'last_heartbeat': None,  # Track last heartbeat separately
        }
        
        # 1. Check RequestLog for page requests
        request_logs = RequestLog.objects.filter(
            user=student.user,
            timestamp__gte=window_start
        ).order_by('-timestamp')
        
        if request_logs.exists():
            latest_log = request_logs.first()
            activities['request_logs'] = list(request_logs[:5])  # Last 5 requests
            latest_activity = latest_log.timestamp
            
            # Also track last heartbeat separately
            heartbeats = request_logs.filter(path='/api/heartbeat/')
            if heartbeats.exists():
                activities['last_heartbeat'] = heartbeats.first().timestamp
        
        # 2. Check ExamAttempt for exam submissions
        exam_attempts = ExamAttempt.objects.filter(
            student=student,
            started_at__gte=window_start
        ).order_by('-completed_at', '-started_at')
        
        if exam_attempts.exists():
            latest_exam = exam_attempts.first()
            activities['exam_activity'] = list(exam_attempts[:3])
            exam_time = latest_exam.completed_at or latest_exam.started_at
            if exam_time:
                if latest_activity is None or exam_time > latest_activity:
                    latest_activity = exam_time
        
        # 3. Check ActiveConnection for direct connections
        active_conn = ActiveConnection.objects.filter(
            student=student,
            is_active=True
        ).order_by('-last_activity').first()
        
        if active_conn:
            activities['connection_activity'] = active_conn
            if latest_activity is None or active_conn.last_activity > latest_activity:
                latest_activity = active_conn.last_activity
        
        activities['last_activity'] = latest_activity
        return activities
    
    @staticmethod
    def update_client_node_status(student, timeout_seconds=None):
        """
        Update client node status based on CONNECTION STATUS, HEARTBEAT, and ACTIVITY.
        Determines: ACTIVE, INACTIVE, or NODE_FAILURE
        
        KEY DISTINCTION (Per User Requirements):
        - ACTIVE: User actively doing something (recent activity)
        - INACTIVE: System connection established but screen off (no activity, but connection active)
        - NODE_FAILURE: System completely disconnected (no active connection)
        
        Connection Status Priority:
        1. Check if ActiveConnection.is_active=True (primary indicator of connection state)
        2. If no active connection, check heartbeat/activity as fallback
        
        Status Logic:
        - ACTIVE: Recent activity (user doing something) within activity_timeout
                  AND either active connection exists OR heartbeat is fresh
        - INACTIVE: No recent activity, but active connection exists OR heartbeat is fresh
                    (system connected, browser open, but no user interaction)
        - NODE_FAILURE: No active connection AND (no heartbeat OR heartbeat beyond timeout)
                        (completely disconnected - connection lost, PC shutdown, WiFi down)
        """
        if timeout_seconds is None:
            timeout_seconds = ClientNodeMonitor.DEFAULT_ACTIVITY_TIMEOUT
        
        now = timezone.now()
        
        # Determine actual connection start time
        connection_start_time = None
        
        # Priority 1: Use student's login_time if they're currently online
        if student.is_online and student.login_time:
            connection_start_time = student.login_time
        
        # Priority 2: Check ActiveConnection for earliest connection
        if not connection_start_time:
            earliest_active_conn = ActiveConnection.objects.filter(
                student=student,
                is_active=True
            ).order_by('connected_at').first()
            
            if earliest_active_conn:
                connection_start_time = earliest_active_conn.connected_at
        
        # Priority 3: Get earliest RequestLog for this user
        if not connection_start_time:
            earliest_request = RequestLog.objects.filter(
                user=student.user
            ).order_by('timestamp').first()
            if earliest_request:
                connection_start_time = earliest_request.timestamp
        
        # Get or create node status
        node_status, created = ClientNodeStatus.objects.get_or_create(
            student=student,
            defaults={
                'ip_address': student.ip_address,
                'activity_timeout_seconds': timeout_seconds,
                'heartbeat_timeout_seconds': timeout_seconds * 2,  # Heartbeat timeout = 2x activity timeout
                'connected_at': connection_start_time
            }
        )
        
        # Update IP address if available
        if student.ip_address:
            node_status.ip_address = student.ip_address
        
        # Get current heartbeat and activity timestamps
        last_heartbeat = node_status.last_heartbeat
        last_activity = node_status.last_activity
        
        heartbeat_timeout = node_status.heartbeat_timeout_seconds
        activity_timeout = node_status.activity_timeout_seconds
        
        # Calculate time differences
        time_since_heartbeat = (now - last_heartbeat).total_seconds() if last_heartbeat else float('inf')
        time_since_activity = (now - last_activity).total_seconds() if last_activity else float('inf')
        
        # CHECK PRIMARY INDICATOR: Is there an active connection?
        # =======================================================
        has_active_connection = ActiveConnection.objects.filter(
            student=student,
            is_active=True
        ).exists()
        
        # DETERMINE STATUS based on connection state and activity
        # ========================================================
        
        # CASE 1: ACTIVE - User doing something recently (and connection is active)
        # - last_activity is fresh (within activity_timeout)
        if time_since_activity <= activity_timeout and has_active_connection:
            node_status.status = 'ACTIVE'
            node_status.failure_detected_at = None
        
        # CASE 2: INACTIVE - Connection is active but no recent user activity
        # - has_active_connection=True
        # - last_activity is stale OR none (beyond activity_timeout OR never)
        elif has_active_connection:
            node_status.status = 'INACTIVE'
            node_status.failure_detected_at = None
        
        # CASE 3: ACTIVE - Fallback for nodes with recent heartbeat/activity but no active_connection record
        # - This handles cases where ActiveConnection might not be updated properly
        elif time_since_activity <= activity_timeout:
            node_status.status = 'ACTIVE'
            node_status.failure_detected_at = None
        
        # CASE 4: INACTIVE - Fallback for nodes with recent heartbeat but no active_connection record
        elif time_since_heartbeat <= heartbeat_timeout:
            node_status.status = 'INACTIVE'
            node_status.failure_detected_at = None
        
        # CASE 5: NODE_FAILURE - Completely disconnected
        # - No active connection
        # - AND no heartbeat for extended period (beyond heartbeat_timeout)
        else:
            node_status.status = 'NODE_FAILURE'
            if not node_status.failure_detected_at:
                node_status.failure_detected_at = now
        
        node_status.save(update_fields=[
            'status', 'last_activity', 'last_heartbeat', 'ip_address', 
            'failure_detected_at', 'connected_at', 'activity_timeout_seconds',
            'heartbeat_timeout_seconds'
        ])
        
        return node_status
    
    @staticmethod
    def get_all_client_nodes_status(timeout_seconds=None):
        """
        Get status of all client nodes (all students).
        Returns sorted by status and activity.
        """
        if timeout_seconds is None:
            timeout_seconds = ClientNodeMonitor.DEFAULT_ACTIVITY_TIMEOUT
        
        # Get all non-admin students
        students = Student.objects.filter(
            user__is_staff=False,
            user__is_superuser=False
        ).select_related('user')
        
        client_nodes = []
        
        for student in students:
            # Update status for each student
            node_status = ClientNodeMonitor.update_client_node_status(
                student, 
                timeout_seconds=timeout_seconds
            )
            
            # Get activity details
            activities = ClientNodeMonitor.get_client_activity_sources(student)
            
            # Calculate connection duration
            now = timezone.now()
            if node_status.connected_at:
                connection_duration = now - node_status.connected_at
                connection_duration_str = ClientNodeMonitor.format_duration(connection_duration)
            else:
                connection_duration_str = "Unknown"
            
            client_nodes.append({
                'node_status': node_status,
                'student': student,
                'username': student.user.username,
                'ip_address': node_status.ip_address,
                'status': node_status.status,
                'status_badge': ClientNodeMonitor.get_status_badge(node_status.status),
                'last_activity': node_status.last_activity,
                'last_activity_formatted': ClientNodeMonitor.format_time_diff(node_status.last_activity) if node_status.last_activity else 'Never',
                'connection_duration': connection_duration_str,
                'activities': activities,
                'recent_requests': activities['request_logs'][:3],
                'exam_activity': activities['exam_activity'][:2],
            })
        
        # Sort: ACTIVE first, then INACTIVE, then NODE_FAILURE
        status_order = {'ACTIVE': 0, 'INACTIVE': 1, 'NODE_FAILURE': 2}
        client_nodes.sort(key=lambda x: (status_order.get(x['status'], 3), -x['last_activity'].timestamp() if x['last_activity'] else 0))
        
        return client_nodes
    
    @staticmethod
    def get_status_badge(status):
        """Return Bootstrap badge class for status"""
        badges = {
            'ACTIVE': {'class': 'bg-success', 'icon': '🟢', 'label': 'ACTIVE'},
            'INACTIVE': {'class': 'bg-warning', 'icon': '🟡', 'label': 'INACTIVE'},
            'NODE_FAILURE': {'class': 'bg-danger', 'icon': '🔴', 'label': 'NODE FAILURE'},
        }
        return badges.get(status, {'class': 'bg-secondary', 'icon': '⚪', 'label': status})
    
    @staticmethod
    def format_time_diff(timestamp):
        """Format time difference in human readable format"""
        if not timestamp:
            return "Never"
        
        now = timezone.now()
        diff = now - timestamp
        seconds = int(diff.total_seconds())
        
        if seconds < 60:
            return f"{seconds}s ago"
        elif seconds < 3600:
            minutes = seconds // 60
            return f"{minutes}m ago"
        elif seconds < 86400:
            hours = seconds // 3600
            return f"{hours}h ago"
        else:
            days = seconds // 86400
            return f"{days}d ago"
    
    @staticmethod
    def format_duration(timedelta_obj):
        """Format duration in human readable format"""
        if not timedelta_obj:
            return "0s"
        
        total_seconds = int(timedelta_obj.total_seconds())
        
        if total_seconds < 60:
            return f"{total_seconds}s"
        elif total_seconds < 3600:
            minutes = total_seconds // 60
            seconds = total_seconds % 60
            return f"{minutes}m {seconds}s"
        else:
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            return f"{hours}h {minutes}m"
    
    @staticmethod
    def check_central_server_health(health_endpoint='/health/'):
        """
        Check central server health status.
        Returns: {'status': 'healthy'/'unhealthy', 'response_time': ms}
        """
        import time
        try:
            from django.test import Client
            client = Client()
            start = time.time()
            response = client.get(health_endpoint)
            response_time = (time.time() - start) * 1000  # Convert to ms
            
            return {
                'status': 'healthy' if response.status_code == 200 else 'unhealthy',
                'response_time': round(response_time, 2),
                'status_code': response.status_code
            }
        except Exception as e:
            return {
                'status': 'unhealthy',
                'error': str(e),
                'response_time': None,
                'status_code': None
            }
    
    @staticmethod
    def get_network_summary(timeout_seconds=None):
        """Get overall network summary"""
        client_nodes = ClientNodeMonitor.get_all_client_nodes_status(timeout_seconds)
        
        total_nodes = len(client_nodes)
        active_nodes = len([n for n in client_nodes if n['status'] == 'ACTIVE'])
        inactive_nodes = len([n for n in client_nodes if n['status'] == 'INACTIVE'])
        failed_nodes = len([n for n in client_nodes if n['status'] == 'NODE_FAILURE'])
        
        server_health = ClientNodeMonitor.check_central_server_health()
        
        return {
            'total_nodes': total_nodes,
            'active_nodes': active_nodes,
            'inactive_nodes': inactive_nodes,
            'failed_nodes': failed_nodes,
            'server_status': server_health['status'],
            'server_response_time': server_health.get('response_time'),
            'client_nodes': client_nodes,
        }
