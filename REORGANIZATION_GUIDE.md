# Project Structure Reorganization Guide

## 📁 New Project Structure

```
cn_exam_network/
│
├── backend/                    # All backend code (Django)
│   ├── manage.py              # Django management script
│   ├── requirements.txt        # Python dependencies
│   ├── db.sqlite3             # SQLite database
│   │
│   ├── cn_project/            # Django settings & config
│   │   ├── settings.py        # (UPDATED for new paths)
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── admin_panel/           # Admin panel app
│   ├── students/              # Students app
│   ├── network_sim/           # Network simulation app
│   │
│   ├── seed_data.py           # Database seeding script
│   ├── run_seed.py
│   ├── test_*.py              # Test files
│   ├── check_*.py             # Check/diagnostic scripts
│   └── [other backend scripts]
│
├── frontend/                   # All frontend code
│   ├── templates/             # HTML templates
│   │   ├── base.html
│   │   ├── admin_panel/
│   │   ├── students/
│   │   └── [other templates]
│   │
│   └── static/                # Static files (CSS, JS, images)
│       ├── css/
│       ├── js/
│       └── [other assets]
│
├── .venv/                     # Virtual environment
├── TECHNOLOGIES/              # Technology documentation
├── README.md                  # Main project readme
├── PROJECT_EXPLANATION.md
├── [other documentation]
│
└── manage_from_root.py        # Helper script to run Django from root
```

## 🚀 Running the Project

### Option 1: Run from Backend Directory (Recommended)

```bash
cd backend
python manage.py runserver
```

### Option 2: Run from Root Directory

```bash
python manage_from_root.py runserver
```

## 📝 Common Commands

### Run Development Server
```bash
cd backend
python manage.py runserver
```

### Apply Migrations
```bash
cd backend
python manage.py migrate
```

### Create Superuser
```bash
cd backend
python manage.py createsuperuser
```

### Seed Test Data
```bash
cd backend
python run_seed.py
```

### Run Tests
```bash
cd backend
python test_api_endpoints.py
```

### Django Shell
```bash
cd backend
python manage.py shell
```

## 🔧 Configuration Changes

### Settings Updated
- ✅ `TEMPLATES[0]['DIRS']` → Points to `frontend/templates`
- ✅ `STATICFILES_DIRS` → Points to `frontend/static`
- ✅ `STATIC_ROOT` → Points to `frontend/static/collected`
- ✅ `DATABASE` → Points to `backend/db.sqlite3`

### Backend Module Paths
- Django apps remain the same structure inside `backend/`
- All imports work as before (e.g., `from admin_panel.views import ...`)

### Frontend Assets
- All templates in `frontend/templates/`
- All CSS/JS in `frontend/static/`
- Static files URL: `/static/` (unchanged)

## 💡 Development Tips

### Adding New Backend Features
1. Create new app in `backend/`:
   ```bash
   cd backend
   python manage.py startapp new_app_name
   ```
2. Add to `INSTALLED_APPS` in `cn_project/settings.py`

### Working with Templates
- Place new templates in `frontend/templates/`
- Reference from views as usual: `render(request, 'template_name.html')`

### Managing Static Files
- Place CSS files in `frontend/static/css/`
- Place JS files in `frontend/static/js/`
- Reference in templates: `{% static 'css/style.css' %}`

### Collecting Static Files (Production)
```bash
cd backend
python manage.py collectstatic
```

## 📦 Installation & Setup

### First-Time Setup
```bash
# 1. Create virtual environment (if not exists)
python -m venv .venv

# 2. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# 3. Install dependencies
cd backend
pip install -r requirements.txt

# 4. Run migrations
python manage.py migrate

# 5. Seed test data (optional)
python run_seed.py

# 6. Run server
python manage.py runserver
```

### Access Admin Panel
- URL: `http://localhost:8000/admin-panel/`
- Username: `admin`
- Password: `adminpass`

## 🔄 Backend to Frontend Communication

### API Endpoints
- Located in `backend/admin_panel/network_api_views.py`
- All JSON responses to `frontend/`
- CORS handled by Django middleware

### Template Context
- Django views pass data to templates
- Templates located in `frontend/templates/`
- Static files served from `frontend/static/`

## 🛠️ Troubleshooting

### Import Errors
- Make sure to run from `backend/` directory
- Or use `python manage_from_root.py`

### Template Not Found
- Check path: `frontend/templates/[template_name]`
- Verify `TEMPLATES['DIRS']` in settings.py

### Static Files Not Loading
- Run `python manage.py collectstatic`
- Check `frontend/static/` folder exists

### Database Issues
- DB is at: `backend/db.sqlite3`
- Reset with: `rm backend/db.sqlite3 && python manage.py migrate`

## 📚 Useful Resources

- Backend: Check `backend/README.md` (if exists)
- Frontend: Check `frontend/README.md` (if exists)
- Documentation: See `*.md` files in root directory

## ✅ Verification Checklist

- [x] Backend folder contains all Django code
- [x] Frontend folder contains templates and static files
- [x] Settings.py updated with new paths
- [x] Helper script `manage_from_root.py` created
- [x] Documentation updated

**You're all set! The project is now organized with backend and frontend in separate folders.** 🎉
