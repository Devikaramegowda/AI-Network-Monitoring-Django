from django.contrib.auth.models import User
from students.models import Student, Exam, Question
from network_sim.models import ServerNode

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin','admin@example.com','adminpass')

nodes = [('node-1','192.168.1.10'),('node-2','192.168.1.11'),('node-3','192.168.1.12')]
for name, ip in nodes:
    ServerNode.objects.get_or_create(name=name, ip_address=ip, defaults={'is_healthy':True,'max_capacity':10})

exam, _ = Exam.objects.get_or_create(title='Computer Networks Sample Exam', defaults={'duration_minutes':60,'total_marks':100,'is_active':True})
if exam.questions.count()==0:
    # Network-related questions
    network_questions = [
        {
            'text': 'Which OSI layer is responsible for routing and logical addressing?',
            'option_a': 'Physical Layer',
            'option_b': 'Data Link Layer',
            'option_c': 'Network Layer',
            'option_d': 'Transport Layer',
            'correct': 'C',
            'marks': 10
        },
        {
            'text': 'What is the primary function of a router in a network?',
            'option_a': 'Forward frames between devices on the same LAN',
            'option_b': 'Route packets between different networks',
            'option_c': 'Manage MAC addresses in a network',
            'option_d': 'Provide power to network devices',
            'correct': 'B',
            'marks': 10
        },
        {
            'text': 'Which TCP/IP protocol is used for reliable data transmission?',
            'option_a': 'UDP',
            'option_b': 'TCP',
            'option_c': 'ICMP',
            'option_d': 'ARP',
            'correct': 'B',
            'marks': 10
        },
        {
            'text': 'What is the IP address range for Class C private networks?',
            'option_a': '10.0.0.0 - 10.255.255.255',
            'option_b': '172.16.0.0 - 172.31.255.255',
            'option_c': '192.168.0.0 - 192.168.255.255',
            'option_d': '224.0.0.0 - 239.255.255.255',
            'correct': 'C',
            'marks': 10
        },
        {
            'text': 'How many usable host addresses are available in a /28 subnet?',
            'option_a': '6 hosts',
            'option_b': '14 hosts',
            'option_c': '30 hosts',
            'option_d': '62 hosts',
            'correct': 'A',
            'marks': 10
        },
        {
            'text': 'What does DHCP (Dynamic Host Configuration Protocol) provide to network devices?',
            'option_a': 'Automatic IP address assignment and network configuration',
            'option_b': 'Encryption of network traffic',
            'option_c': 'Translation of domain names to IP addresses',
            'option_d': 'Forwarding of packets between networks',
            'correct': 'A',
            'marks': 10
        },
        {
            'text': 'What happens when network congestion occurs?',
            'option_a': 'Packet loss, increased latency, and reduced throughput',
            'option_b': 'Automatic network disconnection',
            'option_c': 'All packets are blocked permanently',
            'option_d': 'Network speed increases automatically',
            'correct': 'A',
            'marks': 10
        },
        {
            'text': 'Which protocol is used to translate domain names to IP addresses?',
            'option_a': 'DHCP',
            'option_b': 'DNS',
            'option_c': 'ARP',
            'option_d': 'SMTP',
            'correct': 'B',
            'marks': 10
        },
        {
            'text': 'What is the maximum transmission unit (MTU) size for standard Ethernet?',
            'option_a': '512 bytes',
            'option_b': '1024 bytes',
            'option_c': '1500 bytes',
            'option_d': '2048 bytes',
            'correct': 'C',
            'marks': 10
        },
        {
            'text': 'Which network monitoring metric indicates the time data takes to travel from source to destination?',
            'option_a': 'Bandwidth',
            'option_b': 'Throughput',
            'option_c': 'Latency',
            'option_d': 'Jitter',
            'correct': 'C',
            'marks': 10
        }
    ]
    
    for q_data in network_questions:
        Question.objects.create(
            exam=exam,
            text=q_data['text'],
            option_a=q_data['option_a'],
            option_b=q_data['option_b'],
            option_c=q_data['option_c'],
            option_d=q_data['option_d'],
            correct_answer=q_data['correct'],
            marks=q_data['marks']
        )
print('Seed complete')
