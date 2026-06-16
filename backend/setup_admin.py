import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cn_project.settings')
django.setup()
from django.contrib.auth.models import User
from django.db import connection

# Check database
print('Database:', connection.settings_dict['NAME'])

# Create or update admin user
admin, created = User.objects.get_or_create(username='admin')
admin.set_password('adminpass')
admin.is_staff = True
admin.is_superuser = True
admin.email = 'admin@example.com'
admin.save()
print(f'Admin user: {"created" if created else "updated"} - username={admin.username}, is_staff={admin.is_staff}')

# Verify password
from django.contrib.auth import authenticate
verified = authenticate(username='admin', password='adminpass')
print(f'Password verification: {"SUCCESS" if verified else "FAILED"}')
