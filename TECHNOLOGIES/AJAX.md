# AJAX (Asynchronous JavaScript and XML)

## Overview

AJAX is used extensively for real-time updates in the Network Exam Management System. It allows asynchronous communication between the frontend and backend without page reloads.

## AJAX in Project

### Fetch API (Modern AJAX)

The project uses the modern **Fetch API** instead of XMLHttpRequest for cleaner code.

```javascript
// Basic GET request
fetch('/admin-panel/api/connected-pcs/')
    .then(response => response.json())
    .then(data => console.log(data))
    .catch(error => console.error('Error:', error));

// GET with error handling
fetch('/admin-panel/api/connected-pcs/')
    .then(response => {
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return response.json();
    })
    .then(data => updateUI(data))
    .catch(error => handleError(error));
```

## Real-Time Dashboard Updates

### Example: Network Monitoring Dashboard

```javascript
// admin_panel/templates/admin_panel/network_monitoring.html

class NetworkMonitoringDashboard {
    constructor() {
        this.refreshInterval = 5000;  // 5 seconds
        this.apiUrl = '/admin-panel/api/connected-pcs/';
        this.init();
    }
    
    init() {
        this.startAutoRefresh();
        this.attachEventListeners();
        this.updateDashboard();  // Initial load
    }
    
    startAutoRefresh() {
        setInterval(() => this.updateDashboard(), this.refreshInterval);
    }
    
    async updateDashboard() {
        try {
            const response = await fetch(this.apiUrl, {
                credentials: 'include',  // Include cookies for authentication
                headers: {
                    'Accept': 'application/json'
                }
            });
            
            if (!response.ok) {
                throw new Error('Failed to fetch data');
            }
            
            const data = await response.json();
            console.log('Dashboard updated:', data);
            
            this.updateConnectedPCs(data);
            this.updateLastRefreshTime();
        } catch (error) {
            console.error('Error:', error);
            this.showError('Failed to update dashboard');
        }
    }
    
    updateConnectedPCs(data) {
        const tbody = document.getElementById('connected-pcs-tbody');
        
        if (!data.connected_pcs || data.connected_pcs.length === 0) {
            tbody.innerHTML = '<tr><td colspan="7">No connected PCs</td></tr>';
            return;
        }
        
        let html = '';
        data.connected_pcs.forEach(pc => {
            html += `
                <tr>
                    <td>${pc.username}</td>
                    <td>${pc.ip_address}</td>
                    <td>${pc.connected_at}</td>
                    <td>${pc.server_node}</td>
                    <td>${pc.last_activity}</td>
                </tr>
            `;
        });
        
        tbody.innerHTML = html;
    }
    
    updateLastRefreshTime() {
        const refreshElement = document.getElementById('last-refresh');
        if (refreshElement) {
            refreshElement.textContent = new Date().toLocaleTimeString();
        }
    }
    
    showError(message) {
        const errorDiv = document.getElementById('error-message');
        if (errorDiv) {
            errorDiv.textContent = message;
            errorDiv.style.display = 'block';
        }
    }
    
    attachEventListeners() {
        const refreshBtn = document.getElementById('refresh-btn');
        if (refreshBtn) {
            refreshBtn.addEventListener('click', () => this.updateDashboard());
        }
    }
}

// Initialize when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    new NetworkMonitoringDashboard();
});
```

## AJAX with Forms

### Form Submission via AJAX

```javascript
// Example: Client removal without page reload
document.getElementById('client-form').addEventListener('submit', async (event) => {
    event.preventDefault();  // Prevent default form submission
    
    const formData = new FormData(event.target);
    const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
    
    try {
        const response = await fetch('/admin-panel/clients/', {
            method: 'POST',
            headers: {
                'X-CSRFToken': csrfToken,
                'Content-Type': 'application/x-www-form-urlencoded'
            },
            body: new URLSearchParams(formData),
            credentials: 'include'
        });
        
        if (response.ok) {
            console.log('Client removed successfully');
            showSuccessMessage('Client disconnected');
            setTimeout(() => location.reload(), 1000);  // Reload after success
        } else {
            showErrorMessage('Failed to remove client');
        }
    } catch (error) {
        console.error('Error:', error);
        showErrorMessage('An error occurred');
    }
});
```

## AJAX with JSON

### Sending & Receiving JSON

```javascript
// Send JSON data
async function updateNetworkEvent(eventId, status) {
    const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;
    
    try {
        const response = await fetch('/admin-panel/api/resolve-network-issue/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': csrfToken
            },
            body: JSON.stringify({
                event_id: eventId,
                resolved: status === 'resolved'
            }),
            credentials: 'include'
        });
        
        const data = await response.json();
        
        if (data.success) {
            console.log('Event updated:', data.message);
            return data;
        } else {
            throw new Error(data.message || 'Update failed');
        }
    } catch (error) {
        console.error('Error updating event:', error);
        throw error;
    }
}
```

## Progress Tracking

### Upload Progress (Future feature)

```javascript
// Example for file upload with progress
async function uploadFile(file) {
    const formData = new FormData();
    formData.append('file', file);
    
    const xhr = new XMLHttpRequest();
    
    // Track upload progress
    xhr.upload.addEventListener('progress', (event) => {
        if (event.lengthComputable) {
            const percentComplete = (event.loaded / event.total) * 100;
            console.log(`Upload progress: ${percentComplete}%`);
            updateProgressBar(percentComplete);
        }
    });
    
    // Handle completion
    xhr.addEventListener('load', () => {
        if (xhr.status === 200) {
            console.log('Upload complete');
        }
    });
    
    xhr.open('POST', '/upload/');
    xhr.send(formData);
}
```

## Error Handling in AJAX

### Comprehensive Error Handling

```javascript
async function fetchWithErrorHandling(url, options = {}) {
    try {
        // Timeout after 10 seconds
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), 10000);
        
        const response = await fetch(url, {
            ...options,
            signal: controller.signal
        });
        
        clearTimeout(timeoutId);
        
        // Check HTTP status
        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.message || `HTTP ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        if (error.name === 'AbortError') {
            console.error('Request timeout');
            return { error: 'Request timeout' };
        } else if (error instanceof SyntaxError) {
            console.error('Invalid JSON response');
            return { error: 'Invalid response format' };
        } else {
            console.error('Fetch error:', error);
            return { error: error.message };
        }
    }
}
```

## Loading States & User Feedback

### Visual Feedback

```javascript
// Show loading state
function showLoading() {
    const spinner = document.getElementById('loading-spinner');
    spinner.style.display = 'block';
}

function hideLoading() {
    const spinner = document.getElementById('loading-spinner');
    spinner.style.display = 'none';
}

// Update with loading
async function updateDataWithFeedback() {
    showLoading();
    
    try {
        const data = await fetchWithErrorHandling('/api/data/');
        updateUI(data);
        showSuccessMessage('Data updated successfully');
    } catch (error) {
        showErrorMessage('Failed to update data');
    } finally {
        hideLoading();
    }
}

// Toast notifications
function showMessage(message, type = 'info') {
    const toast = document.createElement('div');
    toast.textContent = message;
    toast.className = `toast toast-${type}`;
    toast.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 1rem;
        background: ${type === 'success' ? '#d4edda' : '#f8d7da'};
        border-radius: 4px;
        z-index: 1000;
    `;
    
    document.body.appendChild(toast);
    
    setTimeout(() => toast.remove(), 3000);
}

function showSuccessMessage(message) {
    showMessage(message, 'success');
}

function showErrorMessage(message) {
    showMessage(message, 'error');
}
```

## Real-World AJAX Pattern in Project

### Client Node Monitor Update

```javascript
// From admin_panel/client_node_monitoring.html

async function updateClientNodeStatus() {
    try {
        const response = await fetch('/admin-panel/api/client-node-status/', {
            credentials: 'include'
        });
        
        const data = await response.json();
        
        // Update stats
        document.getElementById('total-nodes').textContent = data.total_nodes;
        document.getElementById('active-nodes').textContent = data.active_nodes;
        document.getElementById('failed-nodes').textContent = data.failed_nodes;
        
        // Update table
        const tbody = document.getElementById('nodes-table-body');
        let html = '';
        
        data.client_nodes.forEach(node => {
            html += `
                <tr class="status-${node.status.toLowerCase()}">
                    <td>${node.username}</td>
                    <td>${node.ip_address}</td>
                    <td>${node.status}</td>
                    <td>${node.last_activity_formatted}</td>
                    <td>${node.connection_duration}</td>
                </tr>
            `;
        });
        
        tbody.innerHTML = html;
        
        // Update timestamp
        document.getElementById('last-update').textContent = 
            new Date().toLocaleTimeString();
            
    } catch (error) {
        console.error('Error updating client nodes:', error);
    }
}

// Auto-refresh every 5 seconds
setInterval(updateClientNodeStatus, 5000);
```

## AJAX Best Practices

### 1. **Always Include Error Handling**
```javascript
fetch(url)
    .then(response => {
        if (!response.ok) throw new Error('Network error');
        return response.json();
    })
    .catch(error => handleError(error));
```

### 2. **Use Async/Await**
```javascript
async function getData() {
    try {
        const response = await fetch(url);
        const data = await response.json();
        return data;
    } catch (error) {
        console.error(error);
    }
}
```

### 3. **Include Authentication**
```javascript
fetch(url, {
    credentials: 'include',  // Include cookies
    headers: {
        'X-CSRFToken': getCsrfToken()  // CSRF protection
    }
});
```

### 4. **Debounce Frequent Requests**
```javascript
function debounce(func, delay) {
    let timeoutId;
    return function(...args) {
        clearTimeout(timeoutId);
        timeoutId = setTimeout(() => func(...args), delay);
    };
}

// Usage
const debouncedSearch = debounce(performSearch, 300);
searchInput.addEventListener('input', debouncedSearch);
```

### 5. **Cancel Previous Requests**
```javascript
let controller = new AbortController();

function updateData() {
    controller.abort();  // Cancel previous request
    controller = new AbortController();
    
    fetch(url, { signal: controller.signal })
        .then(response => response.json())
        .then(data => updateUI(data));
}
```

## Common AJAX Issues

### Issue: CORS Errors
```javascript
// Solution: Include credentials and proper headers
fetch(url, {
    credentials: 'include',
    headers: {
        'Content-Type': 'application/json'
    }
});
```

### Issue: Stale Data
```javascript
// Solution: Add cache-busting parameter
const timestamp = new Date().getTime();
fetch(`${url}?t=${timestamp}`);
```

### Issue: Race Conditions
```javascript
// Solution: Cancel previous requests
let lastRequest = null;

async function updateData() {
    const currentRequest = {};
    lastRequest = currentRequest;
    
    const data = await fetch(url).then(r => r.json());
    
    if (currentRequest !== lastRequest) {
        return;  // Newer request already made
    }
    
    updateUI(data);
}
```

## Useful Resources

- [MDN Fetch API](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API)
- [AJAX Best Practices](https://www.w3schools.com/xml/ajax_intro.asp)
- [Async/Await](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function)

---

**Last Updated**: June 2026  
**Used In**: Network Exam Management System
