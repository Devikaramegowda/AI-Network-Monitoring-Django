# REST API

## Overview

REST (Representational State Transfer) is the architectural style used for building APIs in the Network Exam Management System. All backend endpoints follow RESTful principles returning JSON responses.

## REST Principles

### HTTP Methods Used

```python
GET     - Retrieve data (safe, idempotent)
POST    - Create new resource (not idempotent)
PUT     - Update entire resource (idempotent)
PATCH   - Partial update (idempotent)
DELETE  - Remove resource (idempotent)
```

## API Endpoints in Project

### 1. **Connected PCs Endpoint**

**Endpoint**: `GET /admin-panel/api/connected-pcs/`

**Purpose**: Get list of all currently connected clients

**Response**:
```json
{
    "success": true,
    "total_connected": 5,
    "connected_pcs": [
        {
            "username": "student1",
            "student_id": "STU001",
            "ip_address": "192.168.1.100",
            "server_node": "Node-1",
            "connected_at": "2026-06-12 15:30:45",
            "last_activity": "2026-06-12 15:35:10",
            "duration_seconds": 285
        }
    ],
    "timestamp": "2026-06-12T15:35:20.123456Z"
}
```

**Implementation**:
```python
# admin_panel/network_api_views.py
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from datetime import timedelta

@require_http_methods(["GET"])
def api_connected_pcs(request):
    """Get list of all currently connected PCs with detailed info"""
    from network_sim.models import ActiveConnection
    
    connections = ActiveConnection.objects.filter(
        is_active=True
    ).select_related('student__user', 'server_node').order_by('-last_activity')
    
    ist_offset = timedelta(hours=5, minutes=30)
    
    connected_pcs = []
    for conn in connections:
        connected_at_ist = (conn.connected_at + ist_offset).strftime('%Y-%m-%d %H:%M:%S')
        last_activity_ist = (conn.last_activity + ist_offset).strftime('%Y-%m-%d %H:%M:%S')
        
        connected_pcs.append({
            'username': conn.student.user.username,
            'student_id': conn.student.student_id,
            'ip_address': conn.ip_address,
            'server_node': conn.server_node.name if conn.server_node else 'Unassigned',
            'connected_at': connected_at_ist,
            'last_activity': last_activity_ist,
            'duration_seconds': int((timezone.now() - conn.connected_at).total_seconds())
        })
    
    return JsonResponse({
        'success': True,
        'total_connected': len(connected_pcs),
        'connected_pcs': connected_pcs,
        'timestamp': timezone.now().isoformat()
    })
```

### 2. **AI Analysis Endpoint**

**Endpoint**: `GET /admin-panel/api/explainable-ai-analysis/`

**Purpose**: Get AI predictions and analysis

**Response**:
```json
{
    "success": true,
    "prediction": "HIGH_CONGESTION",
    "risk_level": "HIGH",
    "confidence": 0.92,
    "contributing_factors": [
        {
            "factor": "Connection_Count",
            "value": 120,
            "impact_percentage": 45
        },
        {
            "factor": "Bandwidth_Usage",
            "value": 85,
            "impact_percentage": 35
        }
    ],
    "reasoning_summary": "Network shows signs of congestion...",
    "anomaly_explanation": "Unusual spike in traffic detected",
    "risk_indicators": ["HIGH_LOAD", "SLOW_RESPONSE"],
    "timestamp": "2026-06-12T15:35:20.123456Z"
}
```

**Implementation**:
```python
# admin_panel/network_api_views.py
from network_sim.ai_congestion_predictor import AICongestionPredictor

@require_http_methods(["GET"])
def api_explainable_ai_analysis(request):
    """Get AI predictions and explainable analysis"""
    try:
        prediction = AICongestionPredictor.predict()
        
        return JsonResponse({
            'success': True,
            'prediction': prediction.get('prediction'),
            'risk_level': prediction.get('risk_level'),
            'confidence': prediction.get('confidence'),
            'contributing_factors': prediction.get('contributing_factors', []),
            'reasoning_summary': prediction.get('reasoning_summary', ''),
            'anomaly_explanation': prediction.get('anomaly_explanation', ''),
            'risk_indicators': prediction.get('risk_indicators', []),
            'timestamp': timezone.now().isoformat()
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)
```

### 3. **Dashboard Data Endpoint**

**Endpoint**: `GET /admin-panel/api/dashboard-data/`

**Purpose**: Get overall dashboard statistics

**Response**:
```json
{
    "success": true,
    "active_clients_count": 15,
    "server_nodes": [
        {
            "name": "Node-1",
            "ip_address": "192.168.1.1",
            "is_healthy": true,
            "current_load": 45,
            "max_capacity": 100
        }
    ],
    "recent_events": [
        {
            "event_type": "CONGESTION",
            "description": "High network congestion detected",
            "severity": "HIGH",
            "timestamp": "2026-06-12T15:30:00Z",
            "resolved": false
        }
    ],
    "congestion_level": "MEDIUM"
}
```

### 4. **Traffic Data Endpoint**

**Endpoint**: `GET /admin-panel/api/traffic-data/`

**Purpose**: Get traffic statistics over time

**Response**:
```json
{
    "timestamps": ["15:00:00", "15:05:00", "15:10:00"],
    "connections": [10, 12, 15],
    "bandwidth": [45.5, 52.3, 68.2],
    "latency": [15, 18, 22],
    "packets": [1000, 1200, 1500]
}
```

## HTTP Status Codes Used

```python
# Success responses
200 OK                   - Successful GET, PUT
201 Created             - Successful POST
204 No Content          - Successful DELETE

# Client errors
400 Bad Request         - Invalid parameters
401 Unauthorized        - Not authenticated
403 Forbidden           - Not authorized
404 Not Found           - Resource doesn't exist
422 Unprocessable       - Invalid data

# Server errors
500 Internal Server Error
503 Service Unavailable
```

## Request/Response Format

### Request with Authentication

```javascript
fetch('/admin-panel/api/connected-pcs/', {
    method: 'GET',
    credentials: 'include',  // Include cookies for authentication
    headers: {
        'Accept': 'application/json',
        'Content-Type': 'application/json',
        'X-CSRFToken': csrfToken  // Django CSRF protection
    }
})
```

### Response Headers

```
Content-Type: application/json
Content-Length: 2048
Cache-Control: no-cache
X-Content-Type-Options: nosniff
```

## Error Handling

### Standard Error Response

```python
return JsonResponse({
    'success': False,
    'error': 'Invalid request',
    'details': 'Student not found'
}, status=404)
```

### Error Response Example

```json
{
    "success": false,
    "error": "Student not found",
    "details": "Student with ID 999 does not exist",
    "error_code": "STUDENT_NOT_FOUND"
}
```

## API Best Practices Implemented

### 1. **Consistent Response Format**

All responses follow this pattern:
```json
{
    "success": true/false,
    "data": {...} or "error": "...",
    "timestamp": "ISO-8601 timestamp"
}
```

### 2. **Versioning** (Ready for future)

```python
# URL structure for future versioning
/api/v1/connected-pcs/
/api/v2/connected-pcs/
```

### 3. **Pagination** (Example for future use)

```python
from django.core.paginator import Paginator

def get_paginated_response(queryset, page_num, page_size=10):
    paginator = Paginator(queryset, page_size)
    page = paginator.get_page(page_num)
    
    return JsonResponse({
        'items': list(page),
        'total': paginator.count,
        'page': page_num,
        'pages': paginator.num_pages,
        'has_next': page.has_next(),
        'has_previous': page.has_previous()
    })
```

### 4. **Filtering & Searching**

```python
# Example filter implementation
from django.db.models import Q

def api_search_connections(request):
    query = request.GET.get('q', '')
    
    connections = ActiveConnection.objects.filter(
        Q(student__user__username__icontains=query) |
        Q(ip_address__icontains=query)
    ).filter(is_active=True)
    
    return JsonResponse({
        'results': list(connections.values())
    })
```

### 5. **Rate Limiting** (For production)

```python
from functools import wraps
from django.core.cache import cache

def rate_limit(calls_per_minute=60):
    def decorator(view_func):
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):
            key = f"rate_limit_{request.user.id}"
            
            count = cache.get(key, 0)
            if count >= calls_per_minute:
                return JsonResponse({
                    'error': 'Rate limit exceeded'
                }, status=429)
            
            cache.set(key, count + 1, 60)
            return view_func(request, *args, **kwargs)
        return wrapper
    return decorator
```

## CORS Headers (For future API expansion)

```python
# If frontend and backend are on different domains
from django.http import HttpResponse

def api_response(data, status=200):
    response = JsonResponse(data, status=status)
    response['Access-Control-Allow-Origin'] = 'https://frontend.example.com'
    response['Access-Control-Allow-Methods'] = 'GET, POST, OPTIONS'
    response['Access-Control-Allow-Headers'] = 'Content-Type, X-CSRFToken'
    return response
```

## API Documentation Format

```
Endpoint: GET /admin-panel/api/connected-pcs/

Authentication: Required (Admin user)

Parameters:
  - filter (optional): Filter by status (active, inactive)
  - page (optional): Page number for pagination (default: 1)
  - limit (optional): Items per page (default: 10)

Response:
  {
    "success": boolean,
    "total_connected": number,
    "connected_pcs": array,
    "timestamp": string (ISO-8601)
  }

Status Codes:
  200: Success
  401: Unauthorized
  403: Forbidden
  500: Server error
```

## Common API Patterns in Project

### Pattern 1: Filtering & Excluding

```python
@require_http_methods(["GET"])
def api_get_students(request):
    students = Student.objects.filter(
        user__is_staff=False,
        user__is_superuser=False
    ).select_related('user')
    
    return JsonResponse({
        'success': True,
        'students': list(students.values('id', 'user__username', 'ip_address'))
    })
```

### Pattern 2: Aggregation

```python
from django.db.models import Count, Avg

@require_http_methods(["GET"])
def api_get_stats(request):
    stats = ActiveConnection.objects.aggregate(
        total_connections=Count('id'),
        avg_duration=Avg('duration')
    )
    
    return JsonResponse({'success': True, 'stats': stats})
```

### Pattern 3: Nested Response

```python
@require_http_methods(["GET"])
def api_get_detailed_status(request):
    nodes = ServerNode.objects.prefetch_related('connections')
    
    data = []
    for node in nodes:
        data.append({
            'node_id': node.id,
            'node_name': node.name,
            'connections': list(
                node.connections.values('id', 'student__user__username')
            )
        })
    
    return JsonResponse({'success': True, 'nodes': data})
```

## Testing APIs with cURL

```bash
# GET request
curl http://localhost:8000/admin-panel/api/connected-pcs/

# GET with headers
curl -H "Accept: application/json" http://localhost:8000/admin-panel/api/dashboard-data/

# POST request
curl -X POST http://localhost:8000/admin-panel/api/logout/ \
  -H "Content-Type: application/json" \
  -d '{"user_id": 123}'

# With cookies (for authenticated requests)
curl -b "sessionid=abc123" http://localhost:8000/admin-panel/api/protected/
```

## Useful Resources

- [REST API Best Practices](https://restfulapi.net/)
- [HTTP Status Codes](https://httpwg.org/specs/rfc7231.html#status.codes)
- [JSON API Specification](https://jsonapi.org/)
- [OpenAPI Specification](https://www.openapis.org/)

---

**Last Updated**: June 2026  
**Used In**: Network Exam Management System
