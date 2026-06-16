# Python 3.8+

## Overview

Python is the core programming language used for developing the entire backend of the Network Exam Management System. It provides the foundation for Django, database operations, and custom business logic.

## Version Information

- **Current Version**: 3.8+
- **Recommended**: 3.10 or higher
- **Minimum Required**: 3.8

## Installation

### Windows

```bash
# Download from https://www.python.org/downloads/
# Or use package manager
choco install python

# Verify installation
python --version
```

### Linux (Ubuntu/Debian)

```bash
sudo apt-get update
sudo apt-get install python3.10
python3 --version
```

### macOS

```bash
brew install python@3.10
python3 --version
```

## Key Features Used in Project

### 1. **Object-Oriented Programming (OOP)**
```python
# Example from network_sim/models.py
class ServerNode(models.Model):
    name = models.CharField(max_length=100)
    ip_address = models.GenericIPAddressField()
    is_healthy = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.name} ({self.ip_address})"
```

### 2. **Data Structures**
```python
# Dictionaries
network_status = {
    'total_connections': 10,
    'congestion_level': 'HIGH',
    'nodes': []
}

# Lists
client_nodes = [node1, node2, node3]

# Sets
active_ips = {ip1, ip2, ip3}
```

### 3. **Functions & Decorators**
```python
# Standard function
def calculate_duration(start_time, end_time):
    return end_time - start_time

# Decorator function
def admin_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            return redirect('login')
        return view_func(request, *args, **kwargs)
    return wrapper
```

### 4. **Exception Handling**
```python
try:
    student = Student.objects.get(id=student_id)
except Student.DoesNotExist:
    messages.error(request, 'Student not found.')
    return redirect('admin_clients')
except Exception as e:
    messages.error(request, f'Error: {str(e)}')
```

### 5. **List Comprehensions**
```python
# Get all active connections
active_conns = [conn for conn in connections if conn.is_active]

# Extract usernames
usernames = [conn.student.user.username for conn in connections]

# Dictionary comprehension
status_map = {node.id: node.status for node in nodes}
```

### 6. **Generators & Iterators**
```python
# Generator function
def get_active_connections():
    for conn in ActiveConnection.objects.filter(is_active=True):
        yield conn

# Using generators
for connection in get_active_connections():
    print(connection.student.user.username)
```

### 7. **Context Managers**
```python
# Used with database transactions
from django.db import transaction

with transaction.atomic():
    conn.is_active = False
    conn.save()
    NetworkEvent.objects.create(...)
```

### 8. **String Formatting**
```python
# F-strings (Python 3.6+)
message = f"User {username} logged in at {timestamp}"

# format() method
description = "Connection from {} at {}".format(ip, time)

# String interpolation
log = 'Error: %s' % error_message
```

## Standard Library Used

### datetime
```python
from datetime import datetime, timedelta, timezone

now = datetime.now()
ist_time = now + timedelta(hours=5, minutes=30)
```

### json
```python
import json

data = {'users': 10, 'status': 'active'}
json_str = json.dumps(data)
parsed = json.loads(json_str)
```

### socket
```python
import socket

hostname = socket.gethostname()
ip_address = socket.gethostbyname(hostname)
```

### logging
```python
import logging

logger = logging.getLogger(__name__)
logger.info("Server started")
logger.error("Connection failed")
```

### collections
```python
from collections import defaultdict, Counter

# Count occurrences
event_counts = Counter(events)

# Default dictionary
data = defaultdict(list)
data['users'].append(user)
```

## Virtual Environments

### Creating Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate on Windows
venv\Scripts\activate

# Activate on Linux/macOS
source venv/bin/activate
```

### Managing Dependencies

```bash
# Install from requirements.txt
pip install -r requirements.txt

# Create requirements.txt
pip freeze > requirements.txt

# Install specific package
pip install Django==4.0
```

## Project-Specific Python Modules

### Custom Modules Used

1. **network_sim/simulator.py** - Network simulation logic
2. **network_sim/ai_congestion_predictor.py** - ML predictions
3. **network_sim/client_node_monitor.py** - Client tracking
4. **network_sim/looping_detector.py** - Issue detection
5. **admin_panel/views.py** - Admin dashboard logic

### Example Usage

```python
from network_sim.simulator import NetworkSimulator
from network_sim.ai_congestion_predictor import AICongestionPredictor

# Get network status
status = NetworkSimulator.get_status()

# Get predictions
predictions = AICongestionPredictor.predict()
```

## Best Practices Used

### 1. **DRY (Don't Repeat Yourself)**
```python
def get_ist_time(utc_datetime):
    """Reusable function for timezone conversion"""
    ist_offset = timedelta(hours=5, minutes=30)
    return utc_datetime + ist_offset
```

### 2. **Type Hints (Python 3.5+)**
```python
def calculate_duration(start: datetime, end: datetime) -> timedelta:
    return end - start
```

### 3. **Docstrings**
```python
def check_network_health():
    """
    Check overall network health status.
    
    Returns:
        dict: Network status with total connections and congestion level
    """
    pass
```

### 4. **Constants**
```python
# settings.py
DEFAULT_ACTIVITY_TIMEOUT = 60  # seconds
IST_OFFSET_HOURS = 5.5
MAX_CONNECTIONS = 1000
```

## Performance Optimization

### Query Optimization
```python
# Use select_related for foreign keys
connections = ActiveConnection.objects.select_related('student', 'server_node')

# Use prefetch_related for reverse relations
students = Student.objects.prefetch_related('connections')
```

### Caching
```python
from functools import lru_cache

@lru_cache(maxsize=128)
def get_network_status():
    # Expensive computation
    return status
```

## Debugging

### Print Debugging
```python
print(f"Debug: {variable}")
print("Value:", value, "Type:", type(value))
```

### Python Debugger (pdb)
```python
import pdb

def function():
    pdb.set_trace()  # Execution will pause here
    # Now you can inspect variables
```

### Django Shell
```bash
python manage.py shell

>>> from students.models import Student
>>> students = Student.objects.all()
>>> print(students)
```

## Common Patterns in Project

### Pattern 1: Model Methods
```python
class ActiveConnection(models.Model):
    # ...
    
    def get_duration(self):
        """Calculate connection duration"""
        return timezone.now() - self.connected_at
```

### Pattern 2: Manager Methods
```python
class NetworkEventManager(models.Manager):
    def active_events(self):
        return self.filter(resolved=False)
```

### Pattern 3: Utility Functions
```python
def format_timestamp(dt):
    """Format datetime to IST string"""
    ist_offset = timedelta(hours=5, minutes=30)
    ist_time = dt + ist_offset
    return ist_time.strftime('%Y-%m-%d %H:%M:%S')
```

## Useful Resources

- [Python Official Documentation](https://docs.python.org/3/)
- [PEP 8 - Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [Real Python Tutorials](https://realpython.com/)
- [Python Tips & Tricks](https://book.pythontips.com/)

## Troubleshooting

### Issue: ImportError
```bash
# Solution: Install missing module
pip install module-name
```

### Issue: Version Mismatch
```bash
# Check Python version
python --version

# Use specific version
python3.10 manage.py runserver
```

### Issue: Virtual Environment Not Activated
```bash
# Activate it
source venv/bin/activate  # Linux/macOS
venv\Scripts\activate     # Windows
```

---

**Last Updated**: June 2026  
**Used In**: Network Exam Management System
