# SQLite3 Database

## Overview

SQLite3 is a lightweight, file-based SQL database used as the default database engine for the Network Exam Management System. It provides simple setup without requiring a separate database server.

## Version Information

- **Current Version**: 3.x
- **Python Support**: sqlite3 module (built-in)
- **File Based**: db.sqlite3

## Installation & Setup

### Check SQLite Installation

```bash
# Check if SQLite is installed
sqlite3 --version

# Access SQLite shell
sqlite3 db.sqlite3

# Exit SQLite shell
.exit
```

### Python Support

```python
import sqlite3

# Connect to database
conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

# Execute query
cursor.execute('SELECT * FROM students_student')
results = cursor.fetchall()

# Close connection
conn.close()
```

## Database File Structure

```
cn_exam_network/
└── db.sqlite3          # SQLite database file (~10-50 MB typical)
```

## Tables in Project

### Students App Tables

**students_student**
```
id | user_id | student_id | ip_address | is_online | disconnected_by_admin | created_at
```

**students_exam**
```
id | title | description | duration_minutes | total_questions | created_at
```

**students_exmattempt**
```
id | student_id | exam_id | score | started_at | submitted_at
```

### Network Sim App Tables

**network_sim_activeconnection**
```
id | student_id | ip_address | connected_at | last_activity | is_active | server_node_id
```

**network_sim_servernode**
```
id | name | ip_address | is_healthy | current_load | max_capacity
```

**network_sim_clientnodestatus**
```
id | student_id | ip_address | status | connected_at | last_activity | last_heartbeat
```

**network_sim_networkevent**
```
id | event_type | affected_student_id | description | severity | timestamp | resolved | resolved_at
```

**network_sim_trafficlog**
```
id | timestamp | active_connections | bandwidth_usage | latency_ms | packet_count
```

## Django ORM with SQLite

### Migrations

```bash
# Create new migrations after model changes
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate

# Show migration status
python manage.py showmigrations

# Revert to previous migration
python manage.py migrate app_name 0001_initial
```

### Migration Files

```python
# network_sim/migrations/0001_initial.py
from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    
    operations = [
        migrations.CreateModel(
            name='ServerNode',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100)),
                ('ip_address', models.GenericIPAddressField()),
            ],
        ),
    ]
```

## Database Operations

### Create (INSERT)

```python
from network_sim.models import ServerNode
from django.utils import timezone

# Single insert
node = ServerNode.objects.create(
    name='Server-1',
    ip_address='192.168.1.1',
    is_healthy=True,
    max_capacity=1000
)

# Bulk insert
nodes = [
    ServerNode(name=f'Node-{i}', ip_address=f'192.168.1.{i}')
    for i in range(1, 11)
]
ServerNode.objects.bulk_create(nodes)
```

### Read (SELECT)

```python
# Get all
all_nodes = ServerNode.objects.all()

# Filter
active_nodes = ServerNode.objects.filter(is_healthy=True)

# Get single
node = ServerNode.objects.get(id=1)

# First/Last
first_node = ServerNode.objects.first()
last_node = ServerNode.objects.last()

# Filter with multiple conditions
connections = ActiveConnection.objects.filter(
    is_active=True
).exclude(
    student__user__is_staff=True
).select_related('student', 'server_node')
```

### Update (UPDATE)

```python
# Single update
node = ServerNode.objects.get(id=1)
node.is_healthy = False
node.save()

# Bulk update
ServerNode.objects.filter(is_healthy=False).update(
    current_load=0
)

# Increment field
from django.db.models import F
ServerNode.objects.filter(id=1).update(
    current_load=F('current_load') + 10
)
```

### Delete (DELETE)

```python
# Single delete
node = ServerNode.objects.get(id=1)
node.delete()

# Bulk delete
ServerNode.objects.filter(is_healthy=False).delete()

# Delete all
ServerNode.objects.all().delete()
```

## Query Optimization

### Select Related (One-to-One, Foreign Key)

```python
# Without select_related - multiple queries
connections = ActiveConnection.objects.all()
for conn in connections:
    print(conn.student.user.username)  # Extra query each iteration

# With select_related - single query
connections = ActiveConnection.objects.select_related('student__user', 'server_node')
for conn in connections:
    print(conn.student.user.username)  # No extra queries
```

### Prefetch Related (Reverse Foreign Key, Many-to-Many)

```python
# Without prefetch_related
students = Student.objects.all()
for student in students:
    exams = student.exam_attempt_set.all()  # Extra query each iteration

# With prefetch_related
students = Student.objects.prefetch_related('exam_attempt_set')
for student in students:
    exams = student.exam_attempt_set.all()  # Uses cached data
```

### Only & Defer

```python
# Get only specific fields
connections = ActiveConnection.objects.only('id', 'ip_address')

# Exclude specific fields
connections = ActiveConnection.objects.defer('description')
```

## Aggregation & Annotation

```python
from django.db.models import Count, Sum, Avg, Max, Min

# Count
total_connections = ActiveConnection.objects.count()

# Aggregate
stats = ActiveConnection.objects.aggregate(
    total=Count('id'),
    avg_load=Avg('server_node__current_load'),
    max_connections=Max('server_node__max_capacity')
)

# Annotate (group by)
from django.db.models import Q
connection_stats = (
    ActiveConnection.objects
    .values('student')
    .annotate(
        conn_count=Count('id'),
        last_activity=Max('last_activity')
    )
)
```

## Raw SQL Queries

```python
# Raw query
connections = ActiveConnection.objects.raw(
    'SELECT * FROM network_sim_activeconnection WHERE is_active = %s',
    [True]
)

# Execute SQL directly
from django.db import connection
with connection.cursor() as cursor:
    cursor.execute(
        "SELECT COUNT(*) FROM network_sim_activeconnection WHERE is_active = 1"
    )
    result = cursor.fetchone()
```

## Database Transactions

```python
from django.db import transaction

# Atomic transaction
@transaction.atomic
def disconnect_all_clients():
    connections = ActiveConnection.objects.filter(is_active=True)
    connections.update(is_active=False)
    
    NetworkEvent.objects.create(
        event_type='DISCONNECTION',
        description='All clients disconnected'
    )

# Context manager
with transaction.atomic():
    # All operations here are atomic
    conn.is_active = False
    conn.save()
```

## Backup & Restore

### Backup Database

```bash
# Copy database file
cp db.sqlite3 db.sqlite3.backup

# Or using Django
python manage.py dumpdata > backup.json
```

### Restore Database

```bash
# Restore from file
cp db.sqlite3.backup db.sqlite3

# Or from JSON
python manage.py loaddata backup.json
```

## Database Inspection

### Django Shell

```bash
python manage.py shell

>>> from network_sim.models import ActiveConnection
>>> connections = ActiveConnection.objects.all()
>>> print(connections.count())
10
>>> for conn in connections:
...     print(conn.student.user.username, conn.ip_address)
```

### SQLite CLI

```bash
sqlite3 db.sqlite3

# List tables
.tables

# Show schema
.schema network_sim_activeconnection

# Query
SELECT username, ip_address FROM network_sim_activeconnection;

# Export to CSV
.mode csv
.output data.csv
SELECT * FROM network_sim_activeconnection;
.quit
```

## Performance Tips

### 1. **Indexing**

```python
class ActiveConnection(models.Model):
    student = models.ForeignKey('students.Student', on_delete=models.CASCADE)
    ip_address = models.GenericIPAddressField(db_index=True)
    is_active = models.BooleanField(default=True, db_index=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['is_active', 'student']),
        ]
```

### 2. **Caching Query Results**

```python
from django.core.cache import cache

def get_active_connections():
    connections = cache.get('active_connections')
    
    if connections is None:
        connections = ActiveConnection.objects.filter(is_active=True)
        cache.set('active_connections', connections, 300)  # 5 minutes
    
    return connections
```

### 3. **Pagination**

```python
from django.core.paginator import Paginator

connections = ActiveConnection.objects.all()
paginator = Paginator(connections, 10)  # 10 per page
page_obj = paginator.get_page(1)
```

## Troubleshooting

### Issue: Database Locked

```python
# Solution: Close all connections
import sqlite3
conn = sqlite3.connect('db.sqlite3', timeout=30)  # 30 second timeout
```

### Issue: Disk Space

```bash
# Check database size
ls -lh db.sqlite3

# Vacuum to optimize
sqlite3 db.sqlite3 "VACUUM;"
```

### Issue: Migration Conflicts

```bash
# Reset migrations (development only!)
rm network_sim/migrations/000*.py
python manage.py makemigrations
python manage.py migrate
```

## Useful Resources

- [SQLite Official Documentation](https://www.sqlite.org/docs.html)
- [Django Database Documentation](https://docs.djangoproject.com/en/4.2/topics/db/)
- [SQLite Browser](https://sqlitebrowser.org/)

---

**Last Updated**: June 2026  
**Used In**: Network Exam Management System
