# CSS3

## Overview

CSS3 (Cascading Style Sheets) is used for styling all frontend interfaces in the Network Exam Management System. All styling is inline or in a centralized CSS file.

## CSS Architecture

### Main CSS File

```
static/css/
└── base.css          # Global styles
```

### Styling Approach

The project primarily uses **inline CSS** for quick styling, but follows a consistent pattern for maintainability.

## Common Styles Used

### 1. **Layout & Spacing**

```css
/* Container width and padding */
.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 0 20px;
}

/* Flexbox layout */
.flex-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
}

/* Grid layout */
.grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 20px;
}

/* Padding and margin */
.section {
    padding: 1.5rem;
    margin-bottom: 1rem;
    background: #f0f4f8;
    border-radius: 5px;
}
```

### 2. **Tables**

```css
/* Table styling */
table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 1rem;
    background: white;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

th {
    padding: 1rem;
    border-bottom: 2px solid #e0e0e0;
    font-weight: bold;
    text-align: left;
    background-color: #f0f0f0;
}

td {
    padding: 0.75rem;
    border-bottom: 1px solid #ddd;
}

tr:hover {
    background-color: #f5f5f5;
}

/* Table alternating row colors */
tbody tr:nth-child(odd) {
    background-color: #fafafa;
}
```

### 3. **Buttons & Forms**

```css
/* Button styles */
button {
    padding: 0.5rem 1rem;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    font-weight: bold;
    transition: all 0.3s ease;
}

button:hover {
    opacity: 0.9;
    transform: translateY(-2px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.2);
}

/* Primary button */
.btn-primary {
    background-color: #3498db;
    color: white;
}

.btn-primary:hover {
    background-color: #2980b9;
}

/* Danger button */
.btn-danger {
    background-color: #e74c3c;
    color: white;
}

.btn-danger:hover {
    background-color: #c0392b;
}

/* Form inputs */
input[type="text"],
input[type="password"],
input[type="email"],
select,
textarea {
    width: 100%;
    padding: 0.75rem;
    margin: 0.5rem 0;
    border: 1px solid #ddd;
    border-radius: 4px;
    font-size: 1rem;
    font-family: inherit;
}

input:focus,
select:focus,
textarea:focus {
    outline: none;
    border-color: #3498db;
    box-shadow: 0 0 5px rgba(52, 152, 219, 0.3);
}

label {
    display: block;
    margin: 1rem 0 0.5rem 0;
    font-weight: bold;
    color: #333;
}
```

### 4. **Status Badges**

```css
/* Status indicators */
.status-badge {
    display: inline-block;
    padding: 0.5rem 1rem;
    border-radius: 20px;
    font-weight: bold;
    font-size: 12px;
}

.status-active {
    background-color: #d4edda;
    color: #155724;
}

.status-inactive {
    background-color: #fff3cd;
    color: #856404;
}

.status-failure {
    background-color: #f8d7da;
    color: #721c24;
}

/* Inline status indicator */
.indicator {
    display: inline-block;
    width: 10px;
    height: 10px;
    border-radius: 50%;
    margin-right: 5px;
}

.indicator-online {
    background-color: #27ae60;
}

.indicator-offline {
    background-color: #e74c3c;
}
```

### 5. **Cards & Components**

```css
/* Card component */
.card {
    background: white;
    border-radius: 5px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    padding: 1.5rem;
    margin-bottom: 1.5rem;
}

.card-header {
    font-size: 1.25rem;
    font-weight: bold;
    margin-bottom: 1rem;
    border-bottom: 2px solid #f0f0f0;
    padding-bottom: 0.5rem;
}

.card-body {
    margin: 1rem 0;
}

.card-footer {
    margin-top: 1rem;
    padding-top: 1rem;
    border-top: 1px solid #f0f0f0;
    font-size: 0.9rem;
    color: #666;
}

/* Alert boxes */
.alert {
    padding: 1rem;
    margin: 1rem 0;
    border-radius: 4px;
    border-left: 4px solid;
}

.alert-success {
    background-color: #d4edda;
    border-color: #28a745;
    color: #155724;
}

.alert-error {
    background-color: #f8d7da;
    border-color: #dc3545;
    color: #721c24;
}

.alert-warning {
    background-color: #fff3cd;
    border-color: #ffc107;
    color: #856404;
}

.alert-info {
    background-color: #d1ecf1;
    border-color: #17a2b8;
    color: #0c5460;
}
```

### 6. **Typography**

```css
/* Headings */
h1, h2, h3, h4, h5, h6 {
    color: #333;
    line-height: 1.2;
    margin: 1rem 0;
}

h1 {
    font-size: 2rem;
    font-weight: bold;
}

h2 {
    font-size: 1.5rem;
    font-weight: bold;
}

/* Body text */
body {
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    font-size: 1rem;
    line-height: 1.6;
    color: #333;
    background-color: #fafafa;
}

p {
    margin: 0.5rem 0;
}

/* Links */
a {
    color: #3498db;
    text-decoration: none;
    transition: color 0.3s ease;
}

a:hover {
    color: #2980b9;
    text-decoration: underline;
}

/* Code */
code {
    background: #f5f5f5;
    padding: 0.25rem 0.5rem;
    border-radius: 3px;
    font-family: 'Courier New', monospace;
}
```

### 7. **Navigation**

```css
/* Navbar */
nav {
    background-color: #2c3e50;
    padding: 1rem;
    box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}

nav ul {
    list-style: none;
    display: flex;
    gap: 2rem;
    margin: 0;
    padding: 0;
}

nav a {
    color: white;
    text-decoration: none;
    font-weight: bold;
    transition: color 0.3s ease;
}

nav a:hover {
    color: #3498db;
}

/* Breadcrumb */
.breadcrumb {
    display: flex;
    gap: 0.5rem;
    margin: 1rem 0;
    padding: 0.5rem;
    background: #f0f0f0;
    border-radius: 4px;
}

.breadcrumb a {
    color: #3498db;
}

.breadcrumb span {
    color: #999;
}
```

### 8. **Dashboard Styles**

```css
/* Dashboard grid */
.dashboard {
    display: grid;
    grid-template-columns: 1fr 3fr;
    gap: 20px;
}

/* Sidebar */
.sidebar {
    background: white;
    padding: 1rem;
    border-radius: 5px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

.sidebar-item {
    padding: 0.75rem;
    margin: 0.5rem 0;
    border-left: 3px solid transparent;
    cursor: pointer;
    transition: all 0.3s ease;
}

.sidebar-item:hover,
.sidebar-item.active {
    background: #f0f0f0;
    border-left-color: #3498db;
}

/* Main content */
.main-content {
    background: white;
    padding: 1.5rem;
    border-radius: 5px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

/* Stats cards */
.stats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
    margin-bottom: 2rem;
}

.stat-card {
    background: white;
    padding: 1.5rem;
    border-radius: 5px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    border-left: 4px solid #3498db;
}

.stat-card h3 {
    margin: 0 0 0.5rem 0;
    color: #999;
    font-size: 0.9rem;
}

.stat-card .value {
    font-size: 2rem;
    font-weight: bold;
    color: #333;
}
```

### 9. **Responsive Design**

```css
/* Mobile styles */
@media (max-width: 768px) {
    .dashboard {
        grid-template-columns: 1fr;
    }
    
    nav ul {
        flex-direction: column;
        gap: 0.5rem;
    }
    
    table {
        font-size: 0.9rem;
    }
    
    th, td {
        padding: 0.5rem;
    }
    
    .stats-grid {
        grid-template-columns: 1fr;
    }
}

/* Tablet styles */
@media (max-width: 1024px) {
    .container {
        padding: 0 15px;
    }
    
    .grid {
        grid-template-columns: repeat(2, 1fr);
    }
}
```

### 10. **Animations & Transitions**

```css
/* Smooth transitions */
* {
    transition: all 0.3s ease;
}

/* Fade in animation */
@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.fade-in {
    animation: fadeIn 0.3s ease;
}

/* Pulse animation */
@keyframes pulse {
    0%, 100% {
        opacity: 1;
    }
    50% {
        opacity: 0.7;
    }
}

.loading {
    animation: pulse 1.5s ease-in-out infinite;
}

/* Slide in animation */
@keyframes slideIn {
    from {
        transform: translateX(-100%);
    }
    to {
        transform: translateX(0);
    }
}

.slide-in {
    animation: slideIn 0.3s ease;
}
```

## Inline Styles Used in Templates

### Examples from Project

```html
<!-- Table styling -->
<table style="width: 100%; border-collapse: collapse; margin-top: 1rem;">
    <tr style="background-color: #f0f0f0; text-align: left;">
        <th style="padding: 0.75rem; border: 1px solid #ddd;">Column</th>
    </tr>
</table>

<!-- Status badge -->
<span style="padding: 0.25rem 0.75rem; border-radius: 4px; 
    background-color: #d4edda; color: #155724; font-weight: bold;">
    🟢 Active
</span>

<!-- Conditional styling -->
<div style="padding: 1rem; background: #f0f0f0; 
    {% if error %}background: #f8d7da; color: #721c24;{% endif %}">
    Content
</div>
```

## CSS Best Practices Used

### 1. **Consistency**
- Consistent color scheme
- Consistent spacing (multiples of 0.25rem, 0.5rem, 1rem)
- Consistent border-radius (4px, 5px)

### 2. **Readability**
- Clear class names
- Organized CSS groups
- Comments for complex styles

### 3. **Performance**
- Minimal CSS
- No excessive nesting
- Efficient selectors

### 4. **Accessibility**
- Sufficient color contrast
- Hover states for interactive elements
- Focus states for inputs

## Color Palette

```css
/* Primary Colors */
--primary: #3498db;      /* Blue */
--danger: #e74c3c;       /* Red */
--success: #27ae60;      /* Green */
--warning: #f39c12;      /* Orange */
--info: #3498db;         /* Blue */

/* Neutral Colors */
--dark: #2c3e50;         /* Dark blue-gray */
--light: #ecf0f1;        /* Light gray */
--border: #ddd;          /* Border gray */

/* Text Colors */
--text-dark: #333;
--text-light: #999;
```

## Useful Resources

- [MDN CSS Reference](https://developer.mozilla.org/en-US/docs/Web/CSS/)
- [CSS Tricks](https://css-tricks.com/)
- [Can I Use](https://caniuse.com/)
- [CSS Color Picker](https://htmlcolorcodes.com/)

---

**Last Updated**: June 2026  
**Used In**: Network Exam Management System
