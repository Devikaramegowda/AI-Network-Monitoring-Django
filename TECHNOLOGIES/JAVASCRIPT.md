# JavaScript (Vanilla)

## Overview

Vanilla JavaScript (ES6+) is used for all frontend interactivity without external frameworks. It handles real-time updates, DOM manipulation, AJAX requests, and timezone conversions.

## Key Features Used

### 1. **Fetch API (AJAX)**

```javascript
// GET request
fetch('/admin-panel/api/connected-pcs/')
    .then(response => response.json())
    .then(data => {
        console.log('Connected PCs:', data.connected_pcs);
        updateTable(data);
    })
    .catch(error => console.error('Error:', error));

// POST request with CSRF token
const csrftoken = document.querySelector('[name=csrfmiddlewaretoken]').value;

fetch('/admin-panel/api/some-endpoint/', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': csrftoken
    },
    body: JSON.stringify({
        action: 'disconnect',
        student_id: 123
    })
})
.then(response => response.json())
.then(data => console.log('Success:', data));

// With credentials for authenticated requests
fetch('/admin-panel/api/dashboard-data/', {
    credentials: 'include',
    headers: {
        'Accept': 'application/json'
    }
})
.then(response => {
    if (!response.ok) throw new Error('Response not ok');
    return response.json();
})
.catch(error => console.error('Error:', error));
```

### 2. **DOM Manipulation**

```javascript
// Select elements
const element = document.getElementById('myElement');
const elements = document.querySelectorAll('.class-name');
const firstDiv = document.querySelector('div');

// Create elements
const newDiv = document.createElement('div');
newDiv.textContent = 'Hello World';
newDiv.className = 'my-class';

// Add to DOM
document.body.appendChild(newDiv);
const parent = document.getElementById('container');
parent.insertBefore(newDiv, parent.firstChild);

// Remove elements
element.remove();
parent.removeChild(child);

// Modify attributes
element.setAttribute('data-id', '123');
element.getAttribute('data-id');
element.removeAttribute('data-id');

// Modify styles
element.style.backgroundColor = 'red';
element.style.display = 'none';
element.classList.add('active');
element.classList.remove('active');
element.classList.toggle('active');
```

### 3. **Event Listeners**

```javascript
// Click events
button.addEventListener('click', function(event) {
    event.preventDefault();
    console.log('Button clicked');
});

// Form submission
form.addEventListener('submit', function(event) {
    event.preventDefault();
    const formData = new FormData(form);
    // Send to server
});

// Keyboard events
document.addEventListener('keydown', function(event) {
    if (event.key === 'Enter') {
        // Handle Enter key
    }
});

// Window events
window.addEventListener('load', function() {
    console.log('Page loaded');
});

window.addEventListener('resize', function() {
    console.log('Window resized');
});

// Multiple events
element.addEventListener('mouseenter', handleMouseEnter);
element.addEventListener('mouseleave', handleMouseLeave);
```

### 4. **Date & Timezone Conversion**

```javascript
// Convert UTC to IST (UTC+5:30)
function convertUTCToIST(utcDateString) {
    const utcDate = new Date(utcDateString);
    const istDate = new Date(utcDate.getTime() + 5.5 * 60 * 60 * 1000);
    
    const year = istDate.getUTCFullYear();
    const month = String(istDate.getUTCMonth() + 1).padStart(2, '0');
    const day = String(istDate.getUTCDate()).padStart(2, '0');
    const hours = String(istDate.getUTCHours()).padStart(2, '0');
    const minutes = String(istDate.getUTCMinutes()).padStart(2, '0');
    const seconds = String(istDate.getUTCSeconds()).padStart(2, '0');
    
    return `${year}-${month}-${day} ${hours}:${minutes}:${seconds}`;
}

// Usage in template
document.querySelectorAll('.local-time[data-utc]').forEach(element => {
    const utcString = element.getAttribute('data-utc');
    const istTime = convertUTCToIST(utcString);
    element.textContent = istTime;
});
```

### 5. **Periodic Updates (Polling)**

```javascript
// Update every 5 seconds
setInterval(function() {
    fetch('/admin-panel/api/connected-pcs/')
        .then(response => response.json())
        .then(data => updateConnectedPCs(data));
}, 5000);

// Update every 10 seconds with delay
setTimeout(function() {
    setInterval(updateDashboard, 10000);
}, 2000);

// Clear interval
const intervalId = setInterval(updateFunction, 5000);
clearInterval(intervalId);
```

### 6. **String Operations**

```javascript
// Template literals
const message = `User ${username} connected at ${time}`;

// String methods
const name = "  John Doe  ";
name.trim();  // "John Doe"
name.toLowerCase();  // "  john doe  "
name.includes("John");  // true
name.split(" ");  // ["John", "Doe"]
"hello".repeat(3);  // "hellohellohello"

// String formatting for display
const duration = 3661;  // seconds
const hours = Math.floor(duration / 3600);
const minutes = Math.floor((duration % 3600) / 60);
const seconds = duration % 60;
const formatted = `${hours}h ${minutes}m ${seconds}s`;
```

### 7. **Array Operations**

```javascript
// Array methods
const numbers = [1, 2, 3, 4, 5];

numbers.map(n => n * 2);  // [2, 4, 6, 8, 10]
numbers.filter(n => n > 2);  // [3, 4, 5]
numbers.reduce((sum, n) => sum + n, 0);  // 15
numbers.find(n => n > 3);  // 4
numbers.some(n => n > 3);  // true
numbers.every(n => n > 0);  // true

// Array from list/set
const divs = Array.from(document.querySelectorAll('div'));
```

### 8. **Object Operations**

```javascript
// Object creation
const connection = {
    id: 1,
    username: "john",
    ip: "192.168.1.1",
    status: "ACTIVE"
};

// Accessing properties
connection.username;  // "john"
connection['ip'];  // "192.168.1.1"

// Object methods
Object.keys(connection);  // ['id', 'username', 'ip', 'status']
Object.values(connection);  // [1, 'john', '192.168.1.1', 'ACTIVE']
Object.entries(connection);  // [['id', 1], ...]

// Spreading
const newConnection = {...connection, status: 'INACTIVE'};
```

### 9. **Form Handling**

```javascript
// Get form data
const form = document.getElementById('login-form');
const formData = new FormData(form);

// Access form fields
const username = form.elements['username'].value;
const password = form.elements['password'].value;

// Form validation
if (!username || username.trim() === '') {
    alert('Username is required');
    return false;
}

// Send form data
const data = Object.fromEntries(formData);
fetch('/api/login/', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(data)
});
```

### 10. **Console Debugging**

```javascript
// Logging
console.log('Info:', value);
console.warn('Warning:', message);
console.error('Error:', error);
console.info('Information');
console.debug('Debug info');

// Grouping
console.group('API Calls');
console.log('Call 1');
console.log('Call 2');
console.groupEnd();

// Timing
console.time('timer');
// ... operations ...
console.timeEnd('timer');  // Shows elapsed time

// Table
console.table(arrayOfObjects);
```

## ES6+ Features Used

### Arrow Functions

```javascript
// Traditional function
function add(a, b) {
    return a + b;
}

// Arrow function
const add = (a, b) => a + b;

// Arrow function with block body
const process = (data) => {
    const result = data.map(item => item * 2);
    return result.filter(item => item > 10);
};
```

### Destructuring

```javascript
// Array destructuring
const [first, second] = [1, 2];

// Object destructuring
const {username, email} = user;
const {status: connectionStatus} = connection;

// In function parameters
function handleConnection({username, ip, status}) {
    console.log(username, ip, status);
}
```

### Template Literals

```javascript
const name = "John";
const age = 30;

// Old way
const message = "Name: " + name + ", Age: " + age;

// Template literal
const message = `Name: ${name}, Age: ${age}`;

// Multiline
const html = `
    <div class="user">
        <h2>${name}</h2>
        <p>Age: ${age}</p>
    </div>
`;
```

### Promises & Async/Await

```javascript
// Promises
function fetchData() {
    return fetch('/api/data/')
        .then(response => response.json())
        .then(data => console.log(data))
        .catch(error => console.error(error));
}

// Async/Await
async function fetchData() {
    try {
        const response = await fetch('/api/data/');
        const data = await response.json();
        console.log(data);
    } catch (error) {
        console.error(error);
    }
}
```

## Real-time Dashboard Example

```javascript
// Complete example from admin_panel/network_monitoring.html
class Dashboard {
    constructor() {
        this.updateInterval = 5000;  // 5 seconds
        this.init();
    }
    
    init() {
        this.startUpdating();
        this.setupEventListeners();
    }
    
    startUpdating() {
        this.updateDashboard();
        setInterval(() => this.updateDashboard(), this.updateInterval);
    }
    
    async updateDashboard() {
        try {
            const response = await fetch('/admin-panel/api/connected-pcs/', {
                credentials: 'include'
            });
            
            if (!response.ok) throw new Error('Response not ok');
            
            const data = await response.json();
            this.updateConnectedPCs(data);
            this.updateLastRefreshTime();
        } catch (error) {
            console.error('Update error:', error);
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
                </tr>
            `;
        });
        
        tbody.innerHTML = html;
    }
    
    updateLastRefreshTime() {
        const timeElement = document.getElementById('last_update');
        if (timeElement) {
            timeElement.textContent = new Date().toLocaleTimeString();
        }
    }
    
    showError(message) {
        const errorDiv = document.getElementById('error-message');
        if (errorDiv) {
            errorDiv.textContent = message;
            errorDiv.style.display = 'block';
        }
    }
    
    setupEventListeners() {
        // Add event listeners for user interactions
        const refreshBtn = document.getElementById('refresh-btn');
        if (refreshBtn) {
            refreshBtn.addEventListener('click', () => this.updateDashboard());
        }
    }
}

// Initialize dashboard
document.addEventListener('DOMContentLoaded', () => {
    new Dashboard();
});
```

## Best Practices

### 1. **Error Handling**
```javascript
try {
    // Code that might throw error
} catch (error) {
    console.error('Error:', error);
    showUserMessage('An error occurred');
} finally {
    // Cleanup code
}
```

### 2. **Comments**
```javascript
// Single line comment

/* Multi-line
   comment */

/**
 * JSDoc comment
 * @param {string} username - The username
 * @returns {Promise} Promise that resolves to user data
 */
function getUser(username) {
    // ...
}
```

### 3. **Performance**
- Minimize DOM manipulation
- Cache frequently accessed elements
- Use event delegation
- Debounce/throttle frequent events

## Useful Resources

- [MDN JavaScript Documentation](https://developer.mozilla.org/en-US/docs/Web/JavaScript/)
- [JavaScript.info Tutorial](https://javascript.info/)
- [ES6+ Features](https://es6-features.org/)

---

**Last Updated**: June 2026  
**Used In**: Network Exam Management System
