from django.core.management.base import BaseCommand
from network_sim.models import ServerNode


class Command(BaseCommand):
    help = 'Initialize server nodes for network load balancing'

    def handle(self, *args, **options):
        # Create default server nodes if they don't exist
        nodes_data = [
            {'name': 'Server-1', 'ip_address': '192.168.1.10'},
            {'name': 'Server-2', 'ip_address': '192.168.1.11'},
            {'name': 'Server-3', 'ip_address': '192.168.1.12'},
        ]
        
        for node_info in nodes_data:
            node, created = ServerNode.objects.get_or_create(
                name=node_info['name'],
                defaults={
                    'ip_address': node_info['ip_address'],
                    'is_healthy': True,
                    'max_capacity': 3,
                    'current_load': 0
                }
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f'Created server node: {node.name}')
                )
            else:
                self.stdout.write(
                    self.style.WARNING(f'Server node already exists: {node.name}')
                )
        
        self.stdout.write(
            self.style.SUCCESS('Server nodes initialization completed!')
        )
