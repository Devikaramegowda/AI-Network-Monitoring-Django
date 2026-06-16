# Django 4.0+

## Overview

Django is the web framework used for building the entire Network Exam Management System. It provides the MVC (Model-View-Controller) architecture, ORM for database operations, built-in admin interface, and URL routing.

## Version Information

- **Current Version**: 4.0+
- **Recommended**: 4.2 LTS
- **Minimum Required**: 4.0

## Installation

```bash
# Install Django
pip install Django==4.2

# Verify installation
django-admin --version
```

## Project Structure

```
cn_exam_network/
├── manage.py                 # Django CLI
├── cn_project/              # Project settings (like Apache VirtualHost)
│   ├── settings.py         # Configuration
│   ├── urls.py             # URL routing
│   ├── wsgi.py             # WSGI application
│   └── asgi.py             # ASGI application
├── students/               # App for student management
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── urls.py             # App URL patterns
│   └── forms.py            # Django forms
├── admin_panel/            # App for admin dashboard
│   ├── views.py            # Admin views
│   └── urls.py             # Admin URL patterns
├── network_sim/            # App for network simulation
│   ├── models.py           # Network models
│   ├── simulator.py        # Simulation logic
│   └── views.py            # Network views
└── templates/              # HTML templates
```

## Key Concepts Used

### 1. **Models (Database Layer)**

```python
# students/models.py
from django.db import models
from django.contrib.auth.models import User

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    student_id = models.CharField(max_length=50, unique=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    is_online = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.user.username
```

### 2. **Views (Business Logic)**

```python
# admin_panel/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from network_sim.models import ActiveConnection

def admin_dashboard(request):
    """Display admin dashboard"""
    active_connections = ActiveConnection.objects.filter(is_active=True)
    context = {
        'total_connections': active_connections.count(),
        'connections': active_connections
    }
    return render(request, 'admin_panel/dashboard.html', context)
```

### 3. **URL Routing**

```python
# cn_project/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('admin-panel/', include('admin_panel.urls')),
    path('students/', include('students.urls')),
]

# admin_panel/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('clients/', views.admin_clients, name='admin_clients'),
    path('api/connected-pcs/', views.api_connected_pcs, name='api_connected_pcs'),
]
```

### 4. **Templates (Presentation Layer)**

```html
<!-- templates/admin_panel/dashboard.html -->
{% extends 'base.html' %}

{% block content %}
<h1>Admin Dashboard</h1>
<p>Total Connections: {{ total_connections }}</p>

{% for conn in connections %}
    <div class="connection-card">
        <h3>{{ conn.student.user.username }}</h3>
        <p>IP: {{ conn.ip_address }}</p>
        <p>Status: {% if conn.is_active %}🟢 Online{% else %}🔴 Offline{% endif %}</p>
    </div>
{% empty %}
    <p>No active connections</p>
{% endfor %}
{% endblock %}
```

### 5. **Forms**

```python
# students/forms.py
from django import forms
from django.contrib.auth.models import User

class LoginForm(forms.Form):
    username = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)

class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    
    class Meta:
        model = User
        fields = ('username', 'email', 'password')
```

## Django ORM (Object-Relational Mapping)

### Query Examples Used in Project

```python
# Get all active connections
active_conns = ActiveConnection.objects.filter(is_active=True)

# Get specific connection with related data
conn = ActiveConnection.objects.select_related('student', 'server_node').get(id=1)

# Aggregate queries
from django.db.models import Count
connection_count = ActiveConnection.objects.filter(is_active=True).count()

# Annotate queries
from django.db.models import F
connections = ActiveConnection.objects.annotate(
    duration=F('last_activity') - F('connected_at')
)

# Raw SQL if needed
connections = ActiveConnection.objects.raw(
    'SELECT * FROM network_sim_activeconnection WHERE is_active = %s',
    [True]
)

# Exclude queries
connections = ActiveConnection.objects.exclude(
    student__user__is_staff=True
)

# Order by
connections = ActiveConnection.objects.order_by('-connected_at')

# Slice results
first_10 = ActiveConnection.objects.all()[:10]
```

## Middleware

### Custom Middleware Used

```python
# network_sim/middleware.py
from django.utils.deprecation import MiddlewareMixin
from .models import RequestLog

class RequestLoggingMiddleware(MiddlewareMixin):
    def process_request(self, request):
        """Log incoming requests"""
        RequestLog.objects.create(
            user=request.user if request.user.is_authenticated else None,
            method=request.method,
            path=request.path,
            ip_address=self.get_client_ip(request),
            timestamp=timezone.now()
        )
        return None
    
    @staticmethod
    def get_client_ip(request):
        """Get client IP address"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip
```

## Decorators

### Custom Decorators Used

```python
# admin_panel/views.py
from functools import wraps

def admin_required(view_func):
    """Check if user is admin"""
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated or not request.user.is_staff:
            return redirect('admin_panel:admin_login')
        return view_func(request, *args, **kwargs)
    return wrapper

# Usage
@admin_required
def admin_dashboard(request):
    # Only accessible to admin users
    pass
```

## Django Features Used

### 1. **Authentication & Authorization**

```python
from django.contrib.auth import authenticate, login, logout

def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('admin_dashboard')
    
    return render(request, 'admin_panel/login.html')
```

### 2. **Messages Framework**

```python
from django.contrib import messages

def disconnect_client(request):
    messages.success(request, 'Client disconnected successfully')
    messages.error(request, 'Error disconnecting client')
    messages.warning(request, 'This action cannot be undone')
    messages.info(request, 'Connection information')
    
    return render(request, 'template.html')
```

### 3. **QuerySet Methods**

```python
# Filter
active = ActiveConnection.objects.filter(is_active=True)

# Exclude
non_admin = Student.objects.exclude(user__is_staff=True)

# Count
total = ActiveConnection.objects.count()

# Exists
has_connections = ActiveConnection.objects.exists()

# Get or Create
conn, created = ActiveConnection.objects.get_or_create(
    student=student,
    defaults={'ip_address': '192.168.1.1'}
)

# Update
ActiveConnection.objects.filter(is_active=True).update(
    last_activity=timezone.now()
)

# Delete
ActiveConnection.objects.filter(is_active=False).delete()
```

### 4. **Database Transactions**

```python
from django.db import transaction

@transaction.atomic
def disconnect_all_clients(request):
    """Atomic operation - all or nothing"""
    connections = ActiveConnection.objects.filter(is_active=True)
    connections.update(is_active=False)
    
    NetworkEvent.objects.create(
        event_type='DISCONNECTION',
        description='All clients disconnected'
    )
```

### 5. **Signal Handlers**

```python
from django.db.models.signals import post_save
from django.dispatch import receiver

@receiver(post_save, sender=Student)
def create_student_profile(sender, instance, created, **kwargs):
    """Create related profile when student is created"""
    if created:
        ClientNodeStatus.objects.create(student=instance)
```

## Settings Configuration

### Key Settings in Project

```python
# cn_project/settings.py

# Timezone
TIME_ZONE = 'UTC'
USE_TZ = True

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Installed Apps
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'students',
    'admin_panel',
    'network_sim',
]

# Middleware
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'network_sim.middleware.RequestLoggingMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
]

# Templates
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [BASE_DIR / 'templates'],
    'APP_DIRS': True,
    'OPTIONS': {
        'context_processors': [
            'django.template.context_processors.debug',
            'django.template.context_processors.request',
            'django.contrib.auth.context_processors.auth',
        ],
    },
}]

# Static Files
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
```

## Management Commands

### Built-in Commands

```bash
# Create database tables
python manage.py migrate

# Create new migration
python manage.py makemigrations

# Start development server
python manage.py runserver

# Access Django shell
python manage.py shell

# Create superuser
python manage.py createsuperuser

# Load data
python manage.py loaddata fixture.json

# Collect static files
python manage.py collectstatic
```

### Custom Management Commands

```python
# network_sim/management/commands/seed_data.py
from django.core.management.base import BaseCommand
from network_sim.models import ServerNode

class Command(BaseCommand):
    help = 'Seed database with sample data'
    
    def handle(self, *args, **options):
        # Create sample server nodes
        ServerNode.objects.create(
            name='Node-1',
            ip_address='192.168.1.1'
        )
        self.stdout.write('Data seeded successfully')
```

## RESTful API with Django

### JSON Responses

```python
# admin_panel/views.py
from django.http import JsonResponse

def api_connected_pcs(request):
    """API endpoint returning JSON"""
    connections = ActiveConnection.objects.filter(is_active=True)
    
    data = {
        'success': True,
        'total_connected': connections.count(),
        'connected_pcs': [
            {
                'username': conn.student.user.username,
                'ip_address': conn.ip_address,
                'connected_at': conn.connected_at.isoformat(),
                'status': 'ACTIVE' if conn.is_active else 'INACTIVE'
            }
            for conn in connections
        ]
    }
    
    return JsonResponse(data)
```

## Template Features

### Template Tags & Filters

```html
<!-- Display logic in templates -->
{% if user.is_authenticated %}
    <p>Welcome, {{ user.username }}</p>
{% else %}
    <a href="{% url 'login' %}">Login</a>
{% endif %}

<!-- Loops -->
{% for connection in connections %}
    <div>{{ connection.student.user.username }}</div>
{% empty %}
    <p>No connections</p>
{% endfor %}

<!-- Filters -->
<p>Time: {{ timestamp|date:"Y-m-d H:i:s" }}</p>
<p>Duration: {{ seconds|add:60 }}</p>

<!-- Include templates -->
{% include 'components/header.html' %}

<!-- Inheritance -->
{% extends 'base.html' %}
{% block content %}
    <!-- Page specific content -->
{% endblock %}
```

## Best Practices Used

### 1. **Separation of Concerns**
- Models handle data
- Views handle logic
- Templates handle presentation

### 2. **DRY (Don't Repeat Yourself)**
- Template inheritance
- Reusable components
- Generic views

### 3. **Security**
- CSRF protection
- SQL injection prevention (using ORM)
- XSS protection
- Authentication checks

### 4. **Scalability**
- Database indexing
- Query optimization
- Caching strategies
- Async tasks (Celery ready)

## Useful Resources

- [Django Official Documentation](https://docs.djangoproject.com/)
- [Django Best Practices](https://docs.djangoproject.com/en/4.2/misc/design-philosophies/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [Real Python Django Tutorials](https://realpython.com/tutorials/django/)

---

**Last Updated**: June 2026  
**Used In**: Network Exam Management System
