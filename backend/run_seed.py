import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'cn_project.settings')
import django
django.setup()

with open('seed_data.py') as f:
    code = f.read()
exec(code)
print('Seed executed')
