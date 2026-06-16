# Network Exam Management System with Self-Healing Capabilities

A comprehensive Django-based network simulation and exam management system designed for monitoring, analyzing, and managing exam networks with intelligent self-healing capabilities.

## Table of Contents

- [Features](#features)
- [Technologies & Stack](#technologies--stack)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Admin Dashboard](#admin-dashboard)
- [API Endpoints](#api-endpoints)
- [Database Models](#database-models)
- [Troubleshooting](#troubleshooting)

---

## Features

### 🎓 Exam Management
- **Student Registration & Authentication** - Secure login and exam registration
- **Exam Sessions** - Create and manage multiple exam sessions
- **Exam Attempts** - Track student exam attempts with timestamps
- **Result Tracking** - Score calculation and result management

### 🌐 Network Simulation & Monitoring
- **Real-time Network Monitoring** - Live network status dashboard
- **Server Node Management** - Configure and monitor multiple server nodes
- **Client Node Tracking** - Monitor individual client nodes and their status
- **Connection Management** - Track active connections with IP addresses and status
- **Traffic Analysis** - Monitor bandwidth usage, latency, and packet counts

### 🔧 Self-Healing Network
- **Automatic Issue Detection** - Identifies network congestion, IP conflicts, looping, and packet loss
- **Auto-Recovery** - Intelligent mechanisms to resolve network issues
- **Timeline Visualization** - Track healing events with detailed history
- **Audit Trail** - Complete network event logging

### 🤖 AI-Powered Analysis
- **Network Congestion Prediction** - Predicts network issues before they occur
- **Risk Assessment** - Calculates risk levels and confidence scores
- **Contributing Factor Analysis** - Identifies root causes of network problems
- **Explainable AI** - Provides reasoning and anomaly explanations

### 📊 Admin Dashboard
- **Real-time Dashboard** - Overview of all network connections and status
- **Client Management** - View and manage connected clients
- **Network Topology Visualization** - Visual representation of network structure
- **Network Logs** - Complete event history with filtering
- **Traffic Monitoring** - Real-time traffic statistics and trends
- **AI Analysis Panel** - Explainable AI predictions and recommendations

---

## Technologies & Stack

### Backend Technologies

#### **Python & Django**
- **Python** - v3.8+ (Core programming language)
- **Django** - v4.0+ (Web framework)
- **SQLite3** - Database engine for data persistence
- **Django Middleware** - Custom request/response processing

#### **Core Libraries**
- **django-extensions** - Django management commands and utilities
- **pytz** - Timezone handling and conversions
- **datetime** - Date and time manipulation
- **json** - JSON serialization for APIs
- **socket** - Network socket operations

#### **Custom Modules**
- **Network Simulator** - Custom simulation engine
- **AI Congestion Predictor** - Machine learning predictions
- **Network Monitor** - Real-time network monitoring
- **Client Node Monitor** - Client status tracking
- **Looping Detector** - Network issue detection

#### **Database**
- **SQLite3** - Lightweight, file-based database
- **Django ORM** - Object-Relational Mapping for database operations
- **Django Migrations** - Database schema versioning

### Frontend Technologies

#### **HTML & Templating**
- **HTML5** - Semantic markup
- **Django Template Engine** - Server-side templating
- **Template Tags & Filters** - Custom template processing
- **Template Inheritance** - Reusable template structure

#### **Styling**
- **CSS3** - Modern cascading stylesheets
- **Inline Styles** - Dynamic style application
- **Responsive Design** - Mobile-friendly layouts
- **CSS Grid & Flexbox** - Layout management

#### **JavaScript**
- **Vanilla JavaScript** - Pure JS (no framework dependencies)
- **Fetch API** - Asynchronous HTTP requests
- **DOM Manipulation** - Dynamic HTML updates
- **Event Listeners** - User interaction handling
- **localStorage** - Client-side data persistence
- **setInterval()** - Periodic updates and refresh
- **Date Objects** - Client-side timezone conversion

#### **Frontend Features**
- **Real-time Updates** - Live dashboard refresh (AJAX)
- **Dynamic Tables** - JavaScript-rendered data tables
- **Timezone Conversion** - Client-side IST (UTC+5:30) display
- **Form Validation** - Client-side input validation
- **Confirmation Dialogs** - User action confirmations
- **Toast Notifications** - Status messages
- **Modals & Popups** - Interactive dialog boxes

### Development & Deployment

#### **Package Management**
- **pip** - Python package manager
- **requirements.txt** - Dependency management

#### **Version Control** (Recommended)
- **Git** - Source code version control
- **GitHub/GitLab** - Repository hosting

#### **Server & Deployment**
- **Django Development Server** - Built-in test server (python manage.py runserver)
- **Gunicorn** (Production) - WSGI HTTP Server
- **Nginx** (Production) - Reverse proxy & web server
- **WSGI** - Python web server interface

#### **Tools & Utilities**
- **Django Admin** - Built-in admin interface
- **Django Management Commands** - Custom CLI commands
- **Django Shell** - Interactive Python shell
- **DB Browser** - SQLite data inspection

### Architecture & Patterns

#### **Backend Patterns**
- **MVC (Model-View-Controller)** - Django MTV architecture
- **ORM (Object-Relational Mapping)** - Django models
- **REST API** - JSON response endpoints
- **Middleware** - Request/response processing pipeline
- **Decorator Pattern** - `@admin_required`, `@require_http_methods`

#### **Frontend Patterns**
- **AJAX** - Asynchronous data loading
- **Event-Driven Architecture** - User interaction handling
- **State Management** - Client-side data persistence
- **Component-Based** - Modular template structure

### Data Flow

```
Student Client
    ↓
HTML Template (Rendered by Django)
    ↓
JavaScript (Fetch API)
    ↓
Django Views (Python)
    ↓
Database (SQLite3)
    ↓
Response (JSON)
    ↓
JavaScript (DOM Update)
    ↓
Updated Page Display
```

### Technology Summary Table

| Layer | Technology | Version | Purpose |
|-------|-----------|---------|---------|
| **Backend** | Python | 3.8+ | Programming language |
| | Django | 4.0+ | Web framework |
| | SQLite | 3.x | Database |
| **Frontend** | HTML5 | - | Markup |
| | CSS3 | - | Styling |
| | JavaScript | ES6+ | Interactivity |
| **APIs** | REST | - | Data exchange |
| | JSON | - | Data format |
| **Deployment** | Gunicorn | - | WSGI server |
| | Nginx | - | Reverse proxy |
| | Docker | - | Containerization |

### Dependencies

Core dependencies (from requirements.txt):
- Django >= 4.0
- pytz
- python-dateutil
- sqlparse
- asgiref

Optional production dependencies:
- gunicorn (production server)
- psycopg2 (PostgreSQL support)
- redis (caching)
- celery (async tasks)

---

## System Architecture

```
cn_exam_network/
├── cn_project/              # Django project settings
├── students/                # Student app (exams, users, authentication)
├── admin_panel/             # Admin dashboard and management
├── network_sim/             # Network simulation engine
│   ├── models.py           # Data models
│   ├── simulator.py        # Network simulation logic
│   ├── network_monitor.py  # Real-time monitoring
│   ├── client_node_monitor.py  # Client node tracking
│   ├── ai_congestion_predictor.py  # AI prediction engine
│   └── looping_detector.py # Network loop detection
├── static/                  # CSS, JavaScript files
├── templates/              # HTML templates
└── manage.py              # Django management script
```

### Key Components

#### **Network Simulator**
- Simulates network conditions (congestion, failures, conflicts)
- Tracks server node health and capacity
- Manages traffic distribution

#### **Client Node Monitor**
- Monitors individual client/student connections
- Tracks heartbeat and activity
- Detects inactive or failed nodes

#### **AI Congestion Predictor**
- Predicts network congestion using ML algorithms
- Calculates risk indicators
- Provides explainable predictions

#### **Looping Detector**
- Detects network looping issues
- Identifies duplicate packets
- Triggers auto-healing procedures

---

## Installation

### Prerequisites
- Python 3.8+
- Django 4.0+
- SQLite3
- pip

### Setup Steps

1. **Clone or Extract Project**
```bash
cd cn_exam_network
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Database Setup**
```bash
python manage.py migrate
```

4. **Create Admin User**
```bash
python manage.py createsuperuser
# Or use hardcoded admin credentials:
# Username: admin
# Password: adminpass
```

5. **Load Sample Data (Optional)**
```bash
python manage.py seed_data
```

6. **Run Development Server**
```bash
python manage.py runserver 0.0.0.0:8000
```

The application will be available at `http://localhost:8000`

---

 ## Configuration

### Django Settings (`cn_project/settings.py`)

```python
# Timezone Configuration
TIME_ZONE = 'UTC'  # Server stores UTC, displays as IST (UTC+5:30)
USE_TZ = True

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3'
    }
}

# Installed Apps
INSTALLED_APPS = [
    'students',
    'admin_panel',
    'network_sim',
    # ... other apps
]
```

### Environment Variables

Create a `.env` file (optional):
```
DJANGO_DEBUG=True
SECRET_KEY=your-secret-key
ALLOWED_HOSTS=localhost,127.0.0.1,0.0.0.0
```

### Timezone Handling

- **Server Storage**: UTC (all times stored as UTC)
- **Display Format**: IST (UTC+5:30) 
- **Conversion**: Applied at view level (server-side) for reliability

---

## Usage

### For Students

1. **Register Account**
   - Navigate to `/students/register/`
   - Create account with username and password

2. **Take Exam**
   - Log in to `/students/login/`
   - Access available exams
   - Start exam from dashboard
   - Submit answers

3. **View Results**
   - Check exam results on student dashboard
   - View score and performance analytics

### For Administrators

1. **Access Admin Dashboard**
   - Navigate to `/admin-panel/login/`
   - Use credentials:
     - Username: `admin`
     - Password: `adminpass`

2. **Monitor Network**
   - Dashboard: Real-time overview
   - Clients: View connected students
   - Network Monitoring: Live traffic stats
   - Network Topology: Visual network structure

3. **Manage Network Issues**
   - View network events and logs
   - Mark issues as resolved
   - Access AI analysis for recommendations

4. **Client Management**
   - Remove individual clients
   - Disconnect all clients
   - View detailed client information

---

## Admin Dashboard

### Dashboard Views

#### **Home Dashboard**
- Total connected clients
- Recent network events
- Server node status
- Network congestion levels

#### **Clients Page** (`/admin-panel/clients/`)
- List of all connected clients
- IP addresses and connection times (IST)
- Individual client removal
- Bulk disconnect option

#### **Client Node Monitoring** (`/admin-panel/client-node-monitoring/`)
- Client node status (ACTIVE/INACTIVE/NODE_FAILURE)
- Last activity and heartbeat tracking
- Connection duration
- Activity sources

#### **Network Monitoring** (`/admin-panel/network-monitoring/`)
- Connected PCs with timestamps (IST)
- Server nodes status
- Real-time traffic updates
- Capacity information

#### **Network Topology** (`/admin-panel/network-topology/`)
- Visual representation of network structure
- Node relationships
- Connection flows

#### **Network Logs** (`/admin-panel/network-logs/`)
- Complete network event history
- Event filtering by type
- Severity levels
- Resolution status

#### **AI Analysis** (`/admin-panel/ai-analysis/`)
- Network congestion predictions
- Risk assessment scores
- Contributing factors
- Anomaly explanations
- Confidence levels

#### **Self-Healing Timeline** (`/admin-panel/self-healing-timeline/`)
- Auto-healing events history
- Issue detection timeline
- Resolution actions
- Event severity tracking

---

## API Endpoints

### Authentication
- `POST /admin-panel/login/` - Admin login
- `GET /admin-panel/logout/` - Admin logout

### Client Management
- `GET /admin-panel/clients/` - List connected clients
- `POST /admin-panel/clients/` - Remove client (action=remove_client, student_id=id)
- `POST /admin-panel/clients/` - Clear all clients (action=clear_clients)

### Network Monitoring
- `GET /admin-panel/api/connected-pcs/` - Get connected PCs with IST timestamps
- `GET /admin-panel/api/dashboard-data/` - Dashboard summary data
- `GET /admin-panel/api/traffic-data/` - Traffic statistics

### AI Analysis
- `GET /admin-panel/api/explainable-ai-analysis/` - AI predictions and analysis

### Network Events
- `GET /admin-panel/api/resolve-network-issue/` - Mark issue as resolved
- `POST /admin-panel/api/resolve-network-issue/` - Resolve network event

### Student API
- `POST /api/submit-exam/` - Submit exam attempt
- `GET /api/exam-status/` - Get current exam status

---

## Database Models

### Students App

**Student**
- `user` - ForeignKey to User
- `student_id` - Unique identifier
- `ip_address` - Current IP address
- `is_online` - Connection status
- `disconnected_by_admin` - Admin disconnect flag
- `created_at` - Registration timestamp

**Exam**
- `title` - Exam name
- `description` - Exam details
- `duration_minutes` - Time limit
- `total_questions` - Question count
- `created_at` - Creation timestamp

**ExamAttempt**
- `student` - ForeignKey to Student
- `exam` - ForeignKey to Exam
- `score` - Obtained score
- `started_at` - Start timestamp
- `submitted_at` - Submission timestamp

### Network Sim App

**ActiveConnection**
- `student` - ForeignKey to Student
- `ip_address` - Client IP
- `connected_at` - Connection time (UTC, displayed as IST)
- `last_activity` - Last activity time
- `is_active` - Connection status
- `server_node` - ForeignKey to ServerNode

**ServerNode**
- `name` - Node identifier
- `ip_address` - Node IP
- `is_healthy` - Health status
- `current_load` - Current capacity usage
- `max_capacity` - Maximum capacity

**ClientNodeStatus**
- `student` - ForeignKey to Student
- `ip_address` - Client IP
- `status` - ACTIVE/INACTIVE/NODE_FAILURE
- `connected_at` - Connection time
- `last_activity` - Last activity time
- `last_heartbeat` - Last heartbeat time

**NetworkEvent**
- `event_type` - CONGESTION/LOOPING/IP_CONFLICT/etc
- `affected_student` - Related student
- `description` - Event details
- `severity` - LOW/MEDIUM/HIGH/CRITICAL
- `timestamp` - Event time (UTC)
- `resolved` - Resolution status

**TrafficLog**
- `timestamp` - Log timestamp
- `active_connections` - Connection count
- `bandwidth_usage` - Bandwidth utilization
- `latency_ms` - Network latency
- `packet_count` - Packet count

---

## Troubleshooting

### Common Issues

#### 1. **Times Showing in Wrong Timezone**
**Problem**: Timestamps not showing in IST (UTC+5:30)
- **Solution**: Server-side conversion is applied in views. Times are stored as UTC but displayed as IST.
- **Check**: Verify `TIME_ZONE = 'UTC'` and `USE_TZ = True` in settings.py

#### 2. **Admin Login Not Working**
**Problem**: Can't access admin panel
- **Solution**: 
  - Ensure admin user exists: `python manage.py createsuperuser`
  - Use credentials: username=`admin`, password=`adminpass`
  - Check if `is_staff` flag is set on user

#### 3. **Clients Not Appearing in Dashboard**
**Problem**: Connected clients not showing
- **Solution**:
  - Verify students are actually connected
  - Check `ActiveConnection` table in database
  - Ensure `is_active=True` on connections
  - Clear browser cache

#### 4. **Network Events Not Detected**
**Problem**: AI analysis not showing predictions
- **Solution**:
  - Start some test connections
  - Trigger network events through simulator
  - Check `network_sim/ai_congestion_predictor.py`
  - Verify event data in `NetworkEvent` table

#### 5. **Database Migration Issues**
**Problem**: Migration errors
- **Solution**:
  ```bash
  python manage.py makemigrations
  python manage.py migrate
  python manage.py migrate --fake-initial  # If first migration
  ```

#### 6. **Port Already in Use**
**Problem**: Can't run server on port 8000
- **Solution**:
  ```bash
  python manage.py runserver 0.0.0.0:8001  # Use different port
  # Or kill existing process
  lsof -i :8000  # Find process
  kill -9 <PID>  # Kill process
  ```

### Debug Mode

Enable debug logging:
```python
# In cn_project/settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'loggers': {
        'network_sim': {
            'handlers': ['console'],
            'level': 'DEBUG',
        },
    },
}
```

### Performance Tips

1. **Database Optimization**
   - Use `select_related()` and `prefetch_related()` for queries
   - Add database indexes on frequently queried fields

2. **Caching**
   - Implement caching for AI predictions
   - Cache network status summaries

3. **Background Tasks**
   - Use Celery for async tasks (network checks, notifications)
   - Schedule periodic cleanup tasks

---

## Project Structure Details

### Key Files

```
cn_exam_network/
├── manage.py                          # Django CLI
├── requirements.txt                   # Python dependencies
├── db.sqlite3                         # SQLite database
│
├── cn_project/
│   ├── settings.py                   # Django configuration
│   ├── urls.py                       # URL routing
│   ├── wsgi.py                       # WSGI application
│   └── asgi.py                       # ASGI application
│
├── students/
│   ├── models.py                     # Student, Exam, ExamAttempt models
│   ├── views.py                      # Student views
│   ├── urls.py                       # Student URL patterns
│   ├── forms.py                      # Login/Register forms
│   └── middleware.py                 # Connection tracking
│
├── admin_panel/
│   ├── views.py                      # Admin dashboard views
│   ├── network_api_views.py          # Network API endpoints
│   ├── urls.py                       # Admin URL patterns
│   └── network_api_urls.py           # API URL patterns
│
├── network_sim/
│   ├── models.py                     # Network models
│   ├── simulator.py                  # Network simulator
│   ├── network_monitor.py            # Real-time monitoring
│   ├── client_node_monitor.py        # Client tracking
│   ├── ai_congestion_predictor.py    # AI prediction
│   ├── looping_detector.py           # Loop detection
│   └── middleware.py                 # Request logging
│
├── templates/
│   ├── base.html                     # Base template
│   ├── admin_panel/
│   │   ├── dashboard.html            # Main dashboard
│   │   ├── clients.html              # Client list
│   │   ├── network_monitoring.html   # Network status
│   │   ├── ai_analysis_panel.html    # AI predictions
│   │   └── ... (other admin templates)
│   └── students/
│       ├── login.html                # Student login
│       ├── exam.html                 # Exam page
│       └── ... (other student templates)
│
└── static/
    ├── css/
    │   └── base.css                  # Styles
    └── js/
        ├── admin_dashboard.js        # Dashboard scripts
        └── exam.js                   # Exam scripts
```

---

## Testing

### Run Tests
```bash
python manage.py test
```

### Test Coverage
```bash
pip install coverage
coverage run --source='.' manage.py test
coverage report
```

### Manual Testing Checklist

- [ ] Admin login works
- [ ] Student registration works
- [ ] Exam submission works
- [ ] Times display in IST format
- [ ] Network monitoring shows connected clients
- [ ] AI analysis provides predictions
- [ ] Client removal works correctly
- [ ] Network events are logged

---

## Deployment

### Production Setup

1. **Set DEBUG = False** in settings.py
2. **Configure ALLOWED_HOSTS**
3. **Use PostgreSQL instead of SQLite**
4. **Collect static files**: `python manage.py collectstatic`
5. **Use Gunicorn**: `gunicorn cn_project.wsgi`
6. **Setup Nginx reverse proxy**
7. **Enable HTTPS/SSL**

### Environment Variables
```bash
export DJANGO_DEBUG=False
export SECRET_KEY=your-production-secret-key
export ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
export DATABASE_URL=postgresql://user:pass@localhost/dbname
```

---

## Support & Documentation

### Additional Resources
- [Django Documentation](https://docs.djangoproject.com/)
- [SQLite Documentation](https://www.sqlite.org/docs.html)
- [Network Monitoring Best Practices](https://en.wikipedia.org/wiki/Network_monitoring)

### Contributing
For bug reports, feature requests, or contributions, please contact the development team.

---

## License

This project is proprietary software. All rights reserved.

---

## Version History

- **v1.0** (Current)
  - Network simulation and monitoring
  - Self-healing capabilities
  - AI-powered analysis
  - Admin dashboard
  - Student exam management
  - Timezone support (IST)

---

**Last Updated**: June 2026  
**Maintainer**: Network Administration Team
