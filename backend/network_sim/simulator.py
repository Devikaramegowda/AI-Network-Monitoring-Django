import random
from django.utils import timezone
from datetime import timedelta

class NetworkSimulator:
    CONGESTION_THRESHOLD = 3
    NODE_FAILURE_THRESHOLD = 5
    PACKET_LOSS_THRESHOLD = 6
    # Keep connections alive for longer so student panels don't close on brief inactivity
    # Set to 2 hours (7200 seconds) to allow >60 minutes of idle time without dropping
    CONNECTION_TIMEOUT = 7200

    @staticmethod
    def cleanup_stale_connections():
        from network_sim.models import ActiveConnection
        cutoff = timezone.now() - timedelta(seconds=NetworkSimulator.CONNECTION_TIMEOUT)
        stale = ActiveConnection.objects.filter(last_activity__lt=cutoff, is_active=True)
        stale.update(is_active=False)
        from students.models import Student
        for conn in ActiveConnection.objects.filter(is_active=False):
            try:
                conn.student.is_online = False
                conn.student.save(update_fields=['is_online'])
            except Exception:
                pass

    @staticmethod
    def get_active_count():
        from network_sim.models import ActiveConnection
        NetworkSimulator.cleanup_stale_connections()
        return ActiveConnection.objects.filter(is_active=True).count()

    @staticmethod
    def assign_server_node(connection):
        from network_sim.models import ServerNode
        nodes = ServerNode.objects.filter(is_healthy=True).order_by('current_load')
        if nodes.exists():
            node = nodes.first()
            connection.server_node = node
            connection.save(update_fields=['server_node'])
            node.current_load = node.connections.filter(is_active=True).count()
            node.save(update_fields=['current_load'])

    @staticmethod
    def check_and_simulate(student=None):
        from network_sim.models import ActiveConnection, NetworkEvent, ServerNode, TrafficLog
        active_count = NetworkSimulator.get_active_count()
        TrafficLog.objects.create(active_connections=active_count, bandwidth_usage=round(active_count*random.uniform(1.5,3.5),2), packet_count=active_count*random.randint(100,500), latency_ms=round(max(5, active_count*random.uniform(8,25)),2))
        for conn in ActiveConnection.objects.filter(is_active=True, server_node__isnull=True):
            NetworkSimulator.assign_server_node(conn)
        for node in ServerNode.objects.all():
            node.current_load = node.connections.filter(is_active=True).count()
            node.save(update_fields=['current_load'])
        if active_count > NetworkSimulator.CONGESTION_THRESHOLD:
            if not NetworkEvent.objects.filter(event_type='CONGESTION', resolved=False).exists():
                NetworkEvent.objects.create(event_type='CONGESTION', affected_student=student, description=f'Network congestion detected! {active_count} active connections.', severity='HIGH' if active_count>5 else 'MEDIUM')
        if active_count > NetworkSimulator.NODE_FAILURE_THRESHOLD:
            healthy_nodes = ServerNode.objects.filter(is_healthy=True)
            if healthy_nodes.count() > 1:
                node_to_fail = healthy_nodes.order_by('-current_load').first()
                if node_to_fail:
                    node_to_fail.is_healthy = False
                    node_to_fail.save(update_fields=['is_healthy'])
                    NetworkEvent.objects.create(event_type='NODE_FAILURE', affected_node=node_to_fail, affected_student=student, description=f'Server node {node_to_fail.name} failed.', severity='CRITICAL')
                    for conn in ActiveConnection.objects.filter(server_node=node_to_fail, is_active=True):
                        conn.server_node = None
                        conn.save(update_fields=['server_node'])
                        NetworkSimulator.assign_server_node(conn)
        if active_count > NetworkSimulator.PACKET_LOSS_THRESHOLD:
            if not NetworkEvent.objects.filter(event_type='PACKET_LOSS', resolved=False).exists():
                NetworkEvent.objects.create(event_type='PACKET_LOSS', affected_student=student, description=f'Packet loss detected! {random.randint(15,45)}% loss.', severity='CRITICAL')
        if active_count <= NetworkSimulator.CONGESTION_THRESHOLD:
            active_events = NetworkEvent.objects.filter(resolved=False).exclude(event_type='RECOVERY')
            if active_events.exists():
                now = timezone.now()
                for event in active_events:
                    event.resolved = True
                    event.resolved_at = now
                    event.save(update_fields=['resolved','resolved_at'])
                NetworkEvent.objects.create(event_type='RECOVERY', description=f'Network recovered. Active connections {active_count}.', severity='LOW', resolved=True, resolved_at=now)
                ServerNode.objects.filter(is_healthy=False).update(is_healthy=True)

    @staticmethod
    def get_status():
        from network_sim.models import ActiveConnection, NetworkEvent, ServerNode
        active_count = NetworkSimulator.get_active_count()
        active_events = NetworkEvent.objects.filter(resolved=False)
        return {'active_connections': active_count, 'congestion': active_events.filter(event_type='CONGESTION').exists(), 'node_failure': active_events.filter(event_type='NODE_FAILURE').exists(), 'ip_conflict': active_events.filter(event_type='IP_CONFLICT').exists(), 'packet_loss': active_events.filter(event_type='PACKET_LOSS').exists(), 'issues': list(active_events.values('event_type','description','severity','timestamp')), 'healthy_nodes': ServerNode.objects.filter(is_healthy=True).count(), 'total_nodes': ServerNode.objects.count(), 'congestion_level': min(100, int((active_count / max(1, NetworkSimulator.CONGESTION_THRESHOLD)) * 50))}
