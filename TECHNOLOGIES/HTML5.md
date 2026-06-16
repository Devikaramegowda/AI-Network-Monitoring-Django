# HTML5

## Overview

HTML5 is used for structuring all web pages in the Network Exam Management System. It provides semantic markup for better accessibility and SEO.

## Key HTML5 Features Used

### 1. **Semantic HTML**

```html
<!-- Header -->
<header>
    <nav>
        <ul>
            <li><a href="/">Home</a></li>
            <li><a href="/dashboard">Dashboard</a></li>
        </ul>
    </nav>
</header>

<!-- Main Content -->
<main>
    <section>
        <article>
            <h1>Title</h1>
            <p>Content</p>
        </article>
    </section>
</main>

<!-- Sidebar -->
<aside>
    <p>Related information</p>
</aside>

<!-- Footer -->
<footer>
    <p>&copy; 2026 Network Exam System</p>
</footer>
```

### 2. **Forms**

```html
<!-- Login Form -->
<form method="POST" action="{% url 'admin_login' %}">
    {% csrf_token %}
    
    <label for="username">Username:</label>
    <input type="text" id="username" name="username" required>
    
    <label for="password">Password:</label>
    <input type="password" id="password" name="password" required>
    
    <button type="submit">Login</button>
    <button type="reset">Clear</button>
</form>

<!-- Search Form -->
<form method="GET" action="/search/">
    <input type="search" name="q" placeholder="Search..." autocomplete="off">
    <button type="submit">Search</button>
</form>

<!-- File Upload -->
<form enctype="multipart/form-data">
    <input type="file" name="document" accept=".pdf,.docx">
    <button type="submit">Upload</button>
</form>
```

### 3. **Data Attributes**

```html
<!-- Store UTC timestamp in data attribute -->
<span class="local-time" data-utc="2026-06-12T10:30:00Z">
    Click to see local time
</span>

<!-- Store IDs for JavaScript manipulation -->
<div class="student-card" data-student-id="123" data-status="active">
    Student Information
</div>

<!-- JavaScript Access -->
<script>
    const studentId = element.getAttribute('data-student-id');
    const status = element.dataset.status;
</script>
```

### 4. **Tables**

```html
<!-- Connected Clients Table -->
<table style="width: 100%; border-collapse: collapse;">
    <thead>
        <tr style="background-color: #f0f0f0;">
            <th style="padding: 0.75rem; text-align: left;">Username</th>
            <th style="padding: 0.75rem; text-align: left;">IP Address</th>
            <th style="padding: 0.75rem; text-align: left;">Connected At</th>
            <th style="padding: 0.75rem; text-align: left;">Status</th>
        </tr>
    </thead>
    <tbody>
        {% for connection in connections %}
        <tr>
            <td style="padding: 0.75rem; border-bottom: 1px solid #ddd;">
                {{ connection.student.user.username }}
            </td>
            <td style="padding: 0.75rem; border-bottom: 1px solid #ddd;">
                {{ connection.ip_address }}
            </td>
            <td style="padding: 0.75rem; border-bottom: 1px solid #ddd;">
                {{ connection.connected_at_ist }}
            </td>
            <td style="padding: 0.75rem; border-bottom: 1px solid #ddd;">
                {% if connection.is_active %}🟢 Online{% else %}🔴 Offline{% endif %}
            </td>
        </tr>
        {% empty %}
        <tr>
            <td colspan="4" style="text-align: center; padding: 1rem;">
                No active connections
            </td>
        </tr>
        {% endfor %}
    </tbody>
</table>
```

### 5. **Accessibility**

```html
<!-- ARIA Labels -->
<button aria-label="Close menu" onclick="closeMenu()">
    ✕
</button>

<!-- Form Labels -->
<label for="search-input">Search:</label>
<input id="search-input" type="search" name="q">

<!-- Semantic Structure -->
<nav aria-label="Main navigation">
    <!-- navigation items -->
</nav>

<!-- Skip Links -->
<a href="#main-content" class="skip-link">Skip to main content</a>
<main id="main-content">
    <!-- Main content -->
</main>
```

## Django Template Integration

### 1. **Template Inheritance**

```html
<!-- templates/base.html -->
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}Network Exam System{% endblock %}</title>
</head>
<body>
    <header>
        <h1>Network Exam Management</h1>
    </header>
    
    <main>
        {% block content %}
        Default content
        {% endblock %}
    </main>
    
    <footer>
        <p>&copy; 2026</p>
    </footer>
</body>
</html>

<!-- templates/admin_panel/dashboard.html -->
{% extends 'base.html' %}

{% block title %}Admin Dashboard{% endblock %}

{% block content %}
<h2>Welcome to Admin Dashboard</h2>
<p>Total Connections: {{ total_connections }}</p>
{% endblock %}
```

### 2. **Template Loops & Conditionals**

```html
<!-- If/Else -->
{% if user.is_authenticated %}
    <p>Welcome, {{ user.username }}</p>
{% else %}
    <a href="{% url 'login' %}">Login</a>
{% endif %}

<!-- For Loop -->
{% for connection in active_connections %}
    <div class="connection">
        <h3>{{ connection.student.user.username }}</h3>
        <p>IP: {{ connection.ip_address }}</p>
    </div>
{% empty %}
    <p>No active connections</p>
{% endfor %}

<!-- For Loop with Counter -->
{% for item in items %}
    <li>{{ forloop.counter }}: {{ item }}</li>
{% endfor %}
```

### 3. **Template Filters**

```html
<!-- Date Formatting -->
<p>Connected: {{ connection.connected_at|date:"Y-m-d H:i:s" }}</p>

<!-- String Operations -->
<p>{{ username|upper }}</p>
<p>{{ description|truncatewords:10 }}</p>
<p>{{ text|linebreaks }}</p>

<!-- Math Operations -->
<p>Total: {{ items|length }}</p>
<p>Sum: {{ values|add:"10" }}</p>
```

## Form Examples from Project

### Admin Client Removal

```html
<form method="post" action="{% url 'admin_panel:admin_clients' %}" style="display: inline;">
    {% csrf_token %}
    <input type="hidden" name="action" value="remove_client">
    <input type="hidden" name="student_id" value="{{ c.student.id }}">
    <button type="submit" 
            onclick="return confirm('Disconnect all connections for {{ c.student.user.username }}?')"
            style="background-color: #e74c3c; color: white; padding: 0.5rem 1rem;">
        🗑️ Remove
    </button>
</form>
```

### Student Login

```html
{% extends 'base.html' %}

{% block content %}
<div class="login-form">
    <h2>Student Login</h2>
    
    {% if messages %}
    <div class="messages">
        {% for message in messages %}
        <p class="message {{ message.tags }}">{{ message }}</p>
        {% endfor %}
    </div>
    {% endif %}
    
    <form method="POST">
        {% csrf_token %}
        
        <div class="form-group">
            <label for="username">Username:</label>
            <input type="text" id="username" name="username" required>
        </div>
        
        <div class="form-group">
            <label for="password">Password:</label>
            <input type="password" id="password" name="password" required>
        </div>
        
        <button type="submit">Login</button>
    </form>
    
    <p>Don't have an account? <a href="{% url 'register' %}">Register here</a></p>
</div>
{% endblock %}
```

## HTML5 Attributes Used

### Data Attributes
```html
<div data-toggle="modal" data-target="#myModal">
    Open Modal
</div>
```

### Input Types
```html
<!-- Various input types -->
<input type="text">
<input type="email" required>
<input type="password">
<input type="number" min="0" max="1000">
<input type="date">
<input type="time">
<input type="search">
<input type="file" accept=".pdf">
```

### Attributes for Validation
```html
<input type="email" required placeholder="Enter email">
<input type="password" minlength="8" required>
<input type="number" min="1" max="100">
<input type="text" pattern="[A-Za-z0-9]+" title="Only alphanumeric">
```

## Responsive Design Basics

```html
<!-- Viewport meta tag for responsiveness -->
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<!-- Responsive table -->
<table style="width: 100%; overflow-x: auto;">
    <!-- Table content -->
</table>

<!-- Responsive div -->
<div style="max-width: 1200px; margin: 0 auto; padding: 0 20px;">
    <!-- Content -->
</div>
```

## Best Practices

### 1. **Semantic HTML**
- Use `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<footer>`
- Use `<button>` for clickable actions, not `<div>`
- Use `<label>` with form inputs

### 2. **Accessibility**
- Always include `alt` text for images
- Use proper heading hierarchy (h1, h2, h3...)
- Include ARIA labels when needed
- Ensure color contrast ratios

### 3. **Performance**
- Minimize inline styles
- Use CSS classes for styling
- Lazy load images
- Optimize images

### 4. **Security**
- Always include CSRF token in forms
- Use form validation
- Escape user input in templates

## Common Patterns in Project

### Success/Error Messages
```html
{% if messages %}
<div class="messages">
    {% for message in messages %}
    <div class="message {{ message.tags }}" style="
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 4px;
        {% if message.tags == 'error' %}
            background-color: #f8d7da;
            color: #721c24;
        {% elif message.tags == 'success' %}
            background-color: #d4edda;
            color: #155724;
        {% endif %}
    ">
        {{ message }}
    </div>
    {% endfor %}
</div>
{% endif %}
```

### Confirmation Dialog
```html
<form method="POST" onsubmit="return confirm('Are you sure?')">
    {% csrf_token %}
    <button type="submit">Delete</button>
</form>
```

## Useful Resources

- [MDN HTML Reference](https://developer.mozilla.org/en-US/docs/Web/HTML/)
- [HTML5 Validator](https://validator.w3.org/)
- [Web Accessibility Standards](https://www.w3.org/WAI/)

---

**Last Updated**: June 2026  
**Used In**: Network Exam Management System
