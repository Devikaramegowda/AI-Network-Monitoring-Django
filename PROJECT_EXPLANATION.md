# CN Exam Network - Complete Project Documentation

## 📌 Project Overview

A comprehensive **Django-based Network Simulation & Exam Proctoring System** designed to:
- Conduct secure online examinations for students
- Simulate realistic network conditions (congestion, failures, packet loss)
- Monitor network health in real-time
- Predict network issues using AI/ML before they occur
- Track student connectivity and activity
- Detect network anomalies (looping, flooding)

**Technology Stack**: Django 4.2+, SQLite3, scikit-learn, pandas, numpy, Bootstrap, JavaScript

---

## 🏗️ Project Architecture

```
cn_exam_network/
├── students/                  # Student management & exam module
├── admin_panel/               # Admin dashboard & monitoring
├── network_sim/               # Network simulation & monitoring
├── cn_project/                # Django main project config
├── templates/                 # HTML templates
├── static/                    # CSS, JS assets
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
└── db.sqlite3                 # SQLite database
```

---

## 📦 Core Modules & Components

### **1. STUDENTS MODULE** (`students/`)
**Purpose**: Manage student accounts, exams, and exam attempts

**Models**:
- `Student` - Student profile linked to Django User
  - Tracks: student_id, department, ip_address, online_status, login_time
  - Admin can disconnect students

- `Exam` - Exam configuration
  - Properties: title, duration_minutes, total_marks, is_active

- `Question` - MCQ questions (A/B/C/D options)
  - Linked to exams, has correct answer and marks

- `ExamAttempt` - Student exam sessions
  - Status: IN_PROGRESS, COMPLETED, INTERRUPTED
  - Tracks score and completion time

- `Answer` - Individual question responses
  - Stores selected answer and correctness flag

**Key Features**:
- Student login/register with IP capture
- Real-time exam interface
- Session tracking
- Result calculation

---

### **2. NETWORK SIMULATION MODULE** (`network_sim/`)
**Purpose**: Simulate, monitor, and analyze network conditions

#### **A. Simulator** (`simulator.py`)
Automatically simulates network events based on active connection count:

| Condition | Event | Severity |
|-----------|-------|----------|
| >3 connections | Network Congestion | MEDIUM/HIGH |
| >5 connections | Node Failure (randomly fails servers) | CRITICAL |
| >6 connections | Packet Loss | CRITICAL |
| ≤3 connections | Network Recovery | LOW |

**Connection Timeout**: 2 hours (prevents false disconnects)

#### **B. Network Monitor** (`network_monitor.py`)
- Real-time network health monitoring
- Event detection and logging
- Traffic analysis

#### **C. Client Node Monitor** (`client_node_monitor.py`)
- Per-student connection health tracking
- Heartbeat detection mechanism
- Configurable failure detection timeouts
  - Activity timeout: 60 seconds
  - Heartbeat timeout: 30 seconds
- Status: ACTIVE, INACTIVE, NODE_FAILURE

#### **D. AI Congestion Predictor** (`ai_congestion_predictor.py`)
**Machine Learning-based prediction system**

**Features**:
- Analyzes real network data (no synthetic data)
- Predicts congestion 5 minutes in advance
- Risk levels: LOW, MEDIUM, HIGH

**Features Analyzed**:
```
- requests_per_second      (current request rate)
- active_client_count      (number of active connections)
- repeated_request_count   (looping detection)
- looping_frequency        (% of repeated requests)
- average_latency          (network response time)
- bandwidth_usage          (current consumption)
- connection_growth        (growth rate of connections)
- high_severity_events     (recent critical issues)
```

**ML Models Available**:
- RandomForest (default) - Best accuracy
- DecisionTree - Fast prediction
- LogisticRegression - Linear relationships

**Thresholds**:
- Congestion: 5+ active connections
- Looping: 15 requests/10s
- Traffic Growth: 30% increase

#### **E. Looping Detector** (`looping_detector.py`)
**Purpose**: Detect network looping/flooding (excessive requests from same IP)

**Detection Method**:
- Analyzes RequestLog for repeated patterns
- Default threshold: 20 requests per 10 seconds
- Calculates request frequency (requests/second)

**Severity Assignment**:
- CRITICAL: >50 req/s
- HIGH: 30-50 req/s
- MEDIUM: 15-30 req/s
- LOW: <15 req/s

**Capabilities**:
- Get looping statistics (aggregated data)
- Analyze request timeline for specific IP
- Export detection reports
- Create NetworkEvent records

---

### **3. ADMIN PANEL MODULE** (`admin_panel/`)
**Purpose**: Comprehensive admin dashboard for network & exam monitoring

#### **Dashboard Views**:
1. **Main Dashboard** - Overview of all systems
2. **Network Monitoring** - Real-time network events
3. **Client Node Monitoring** - Per-student connection status
4. **Traffic Analysis** - Bandwidth, latency, packet metrics
5. **Network Logs** - All request logs
6. **Clients Status** - Active student connections

#### **REST API Endpoints**:

| Endpoint | Method | Purpose | Response |
|----------|--------|---------|----------|
| `/admin-panel/api/ai-congestion-prediction/` | GET | Get current congestion risk | `{prediction, confidence_percentage, current_metrics, suggested_action}` |
| `/admin-panel/api/ai-prediction-details/` | GET | Detailed ML metrics | Feature breakdown, training status |
| `/admin-panel/api/looping-detection/` | GET | Detect current looping issues | List of detected IPs with frequency |
| `/admin-panel/api/looping-statistics/` | GET | Aggregated looping stats | Total requests, unique IPs, issue counts |
| `/admin-panel/api/looping-timeline/` | GET | Request history for IP | Chronological request list |
| `/admin-panel/api/client-node-status/` | GET | Student connection health | Per-student status, heartbeat data |

**Query Parameters**:
- `threshold` - Custom detection threshold
- `time_window` - Analysis window (default: 300s)
- `ip` - Specific IP to analyze
- `limit` - Result limit

**Authentication**: Admin login required (403 if not authorized)

---

## 🗄️ Database Models

### **Network Models** (`network_sim/models.py`)

```
ServerNode
├── name, ip_address
├── is_healthy, current_load, max_capacity
└── last_health_check

ActiveConnection
├── student (ForeignKey)
├── ip_address, session_key
├── connected_at, last_activity
├── is_active, server_node
└── Tracks active student connections

NetworkEvent (6 Event Types)
├── CONGESTION - Network congestion detected
├── NODE_FAILURE - Server node failed
├── IP_CONFLICT - IP address conflict
├── PACKET_LOSS - Packet loss detected
├── LOOPING - Network looping/flooding
├── RECOVERY - Network recovered
├── Severity: LOW, MEDIUM, HIGH, CRITICAL
└── Tracking: timestamp, resolved_at, affected_student/node

RequestLog
├── timestamp, path, method, status_code
├── user, ip_address, server_port
├── is_authenticated, is_login_attempt, login_success
└── Used by AI and looping detector for analysis

TrafficLog
├── active_connections, bandwidth_usage
├── packet_count, latency_ms
└── Sampled periodically for network metrics

ClientNodeStatus (Per-Student Monitoring)
├── student (OneToOne)
├── ip_address, status
├── last_activity, last_heartbeat
├── failure_detected_at
├── activity_timeout_seconds (default: 60)
├── heartbeat_timeout_seconds (default: 30)
└── Detects individual student disconnections
```

### **Student Models** (`students/models.py`)

```
Student ← OneToOne ← User

Exam
├── title, description, duration_minutes, total_marks
└── Questions (Reverse FK)

Question
├── exam (FK), text
├── options: option_a, option_b, option_c, option_d
├── correct_answer, marks
└── Answers (Reverse FK)

ExamAttempt
├── student, exam, started_at, completed_at
├── score, total_marks, status
└── Answers (Reverse FK)

Answer
├── attempt (FK), question (FK)
├── selected_answer, is_correct
└── Individual question response
```

---

## 🔧 Middleware & Tracking

### **Request Logging Middleware** (`network_sim/middleware.py`)
- Logs all HTTP requests to RequestLog
- Captures: path, method, status, IP, authentication status
- Detects login attempts and success/failure
- Feeds data to AI predictor and looping detector

### **Connection Tracking Middleware** (`students/middleware.py`)
- Tracks student connection state
- Updates last_activity timestamp
- Monitors session lifecycle

---

## 🚀 How It Works - Complete Flow

### **Student Exam Flow**:
```
1. Student Logs In
   ↓ (student_login view)
   - Creates Student profile if not exists
   - Captures IP address
   - Creates ActiveConnection record
   - Session created
   
2. Middleware Tracks Activity
   ↓ (RequestLoggingMiddleware)
   - All requests logged to RequestLog
   - Updates ConnectionTrackingMiddleware
   
3. Student Takes Exam
   ↓ (exam.html)
   - Submits answers
   - Responses logged
   - Score calculated
   
4. Background Simulation
   ↓ (check_and_simulate every request)
   - Counts active connections
   - Creates TrafficLog entry
   - Simulates network events if thresholds exceeded
   - Records NetworkEvent if issues detected
```

### **Network Monitoring Flow**:
```
1. Simulator Checks Status
   ↓ (every request via check_and_simulate)
   - Gets active connection count
   - Analyzes traffic patterns
   - Triggers event creation
   
2. AI Predictor Analyzes
   ↓ (called from dashboard)
   - Extracts features from RequestLog, TrafficLog
   - Trains ML model on historical data
   - Predicts risk level
   - Returns confidence score
   
3. Looping Detector Analyzes
   ↓ (called from API)
   - Scans RequestLog for repeated patterns
   - Calculates request frequency per IP
   - Assigns severity based on frequency
   - Returns detected issues
   
4. Admin Views Dashboard
   ↓ (refreshes every 3 seconds)
   - Fetches latest NetworkEvents
   - Gets AI prediction
   - Shows looping statistics
   - Updates traffic metrics
```

---

## 📊 Key Features Summary

### ✅ **Student Management**
- Registration & authentication
- Profile management
- Exam enrollment
- Result tracking

### ✅ **Exam System**
- Multi-question exams
- Multiple choice questions (A/B/C/D)
- Timed exam sessions
- Auto-save answers
- Score calculation

### ✅ **Network Simulation**
- Automatic event generation
- Realistic network conditions
- Server node management
- Load balancing simulation

### ✅ **Real-Time Monitoring**
- Active connection tracking
- Live traffic analysis
- Network event logging
- Student activity monitoring

### ✅ **AI/ML Capabilities**
- Congestion prediction (5 min ahead)
- ML-based risk assessment
- Historical trend analysis
- Configurable thresholds

### ✅ **Anomaly Detection**
- Looping/flooding detection
- Client node failure detection
- Packet loss detection
- IP conflict detection

### ✅ **Admin Dashboard**
- Real-time visualization
- Network event dashboard
- Traffic analytics
- Per-student connection status
- REST API for external integration

---

## 🎯 Configuration & Thresholds

**Simulator Thresholds** (`network_sim/simulator.py`):
- Congestion: >3 active connections
- Node Failure: >5 active connections
- Packet Loss: >6 active connections

**AI Predictor Thresholds** (`network_sim/ai_congestion_predictor.py`):
- Congestion: 5+ active connections
- Looping: 15 requests/10s
- Traffic Growth: 30% increase
- Training window: 1 hour of historical data
- Prediction window: 5 minutes look-ahead

**Looping Detector Thresholds** (`network_sim/looping_detector.py`):
- Default threshold: 20 req/10s
- Configurable via API query parameters

**Client Node Monitor Timeouts** (`network_sim/models.py`):
- Activity timeout: 60 seconds
- Heartbeat timeout: 30 seconds

---

## 🔐 Security Features

- Django CSRF protection
- Admin authentication required for sensitive endpoints
- Session-based user tracking
- IP address validation
- User authentication checks on all views

---

## 📦 Dependencies

```
django>=4.2
scikit-learn>=1.3.0
pandas>=2.0.0
numpy>=1.24.0
```

---

## 🚀 Quick Start

### 1. **Setup Environment**
```bash
python -m venv .venv
.\.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac
```

### 2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

### 3. **Run Migrations**
```bash
python manage.py migrate
```

### 4. **Create Admin User** (if needed)
```bash
python manage.py createsuperuser
```

### 5. **Run Development Server**
```bash
python manage.py runserver
```

### 6. **Access the System**
- Student Portal: http://localhost:8000/
- Admin Panel: http://localhost:8000/admin-panel/
- Default Admin: username: `admin`, password: `adminpass`

---

## 📝 File Structure Reference

**Student App**:
- `students/views.py` - Student login, dashboard, exam interface
- `students/models.py` - Student, Exam, Question, ExamAttempt, Answer
- `students/forms.py` - Login & registration forms
- `students/middleware.py` - Connection tracking

**Admin App**:
- `admin_panel/views.py` - Admin dashboard, API endpoints
- `admin_panel/network_api_views.py` - AI & looping detection APIs
- `admin_panel/urls.py` - Route definitions

**Network Simulation App**:
- `network_sim/models.py` - Network-related database models
- `network_sim/simulator.py` - Event simulation engine
- `network_sim/ai_congestion_predictor.py` - ML-based prediction
- `network_sim/looping_detector.py` - Anomaly detection
- `network_sim/client_node_monitor.py` - Per-student monitoring
- `network_sim/middleware.py` - Request logging
- `network_sim/views.py` - Network-related API views

**Templates**:
- `templates/base.html` - Base template
- `templates/students/` - Student pages
- `templates/admin_panel/` - Admin dashboard pages

**Static**:
- `static/js/admin_dashboard.js` - Dashboard update script
- `static/js/exam.js` - Exam interface script
- `static/css/base.css` - Styling

---

## 🔍 Debugging & Diagnostics

**Available Scripts**:
- `check_status.py` - Check current system status
- `detailed_diagnostic.py` - Detailed system diagnostics
- `debug_heartbeat.py` - Debug heartbeat issues
- `test_api_endpoints.py` - Test all APIs
- `test_looping_detection.py` - Test looping detector
- `test_ai_prediction.py` - Test AI predictor
- `analysis_report.py` - Generate analysis reports

**Run Diagnostics**:
```bash
python detailed_diagnostic.py
python check_status.py
```

---

## 📌 Important Notes

- All network events are recorded in database for audit trail
- AI predictions use only real request data (no synthetic generation)
- Looping detection uses configurable thresholds for flexibility
- Client node monitoring runs per-student for accurate failure detection
- Connection timeout is 2 hours to prevent false student disconnects during exams
- Dashboard updates in real-time (3-second refresh rate)

---

## 📞 Support

For issues or questions about specific components:
1. Check diagnostic outputs: `python detailed_diagnostic.py`
2. Review system status: `python check_status.py`
3. Test specific features: `python test_*.py`
4. Check admin dashboard for live monitoring

---

**Last Updated**: June 2, 2026
**Version**: 1.0
**Status**: Production Ready
