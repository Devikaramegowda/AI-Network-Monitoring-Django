# Quick Start Guide - Network Topology Visualization

## ✅ Implementation Complete!

Your Django admin dashboard now includes a **REAL-TIME NETWORK TOPOLOGY VISUALIZATION** section.

---

## 🚀 Get Started (3 Steps)

### Step 1: Verify Installation
The following files have been automatically updated:

```
✓ admin_panel/network_api_views.py    - Added 2 new API endpoints
✓ admin_panel/urls.py                 - Added 3 new URL routes
✓ admin_panel/views.py                - Added network_topology_visualization view
✓ templates/admin_panel/network_topology.html - New template created
✓ templates/admin_panel/dashboard.html - Added "Live Topology" link
```

### Step 2: Start Django Server
```bash
cd "c:\Users\DELL\Desktop\self heal network - Copy3 ip conflict - Copy\cn_exam_network"
python manage.py runserver
```

### Step 3: Access the Topology Dashboard

1. **From Dashboard:**
   - Login to Admin Dashboard
   - Click "🔗 Live Topology" button

2. **Direct URL:**
   - Navigate to: `http://localhost:8000/admin/network-topology/`

---

## 🎯 Key Features

### Real-Time Updates
- Automatically refreshes every 3 seconds
- Shows real ClientNodeStatus data
- Toggle auto-refresh with checkbox
- Live statistics cards

### Interactive Visualization
- Drag nodes to rearrange
- Hover for detailed information
- Zoom and pan the graph
- Color-coded status indicators

### Live Data Display
- Connected client nodes
- IP addresses
- Node status (ACTIVE/INACTIVE/NODE_FAILURE/RECOVERED)
- Last heartbeat and activity timestamps
- Connection duration

### Network Statistics
- Total connected nodes
- Active/Inactive/Failed count
- Network health score (0-100%)
- Network status (HEALTHY/DEGRADED/CRITICAL)
- Average heartbeat delay

---

## 🎨 Color Legend

```
🟢 Green   = ACTIVE     (Connected and healthy)
🟠 Orange  = INACTIVE   (Present but inactive)
🔴 Red     = FAILED     (Connection lost or failed)
🔵 Blue    = RECOVERED  (Previously failed, now recovered)
```

---

## 📊 Data Flow

```
ClientNodeStatus Model
        ↓
API Endpoint (api_network_topology)
        ↓
JavaScript AJAX (every 3 seconds)
        ↓
vis.js Visualization
        ↓
Interactive Dashboard
```

---

## 🔧 Configuration

### Change Auto-Refresh Interval
Edit `templates/admin_panel/network_topology.html`:
```javascript
CONFIG.refreshInterval = 5000;  // Change 3000 to 5000 (5 seconds)
```

### Disable Auto-Physics
Edit the vis.js options in template:
```javascript
physics: {
    enabled: false  // Change to false for static layout
}
```

---

## ✨ Features Preserved

✅ Exam system - Fully functional
✅ Authentication - Unchanged  
✅ Network monitoring - Fully functional
✅ AI predictions - Unchanged
✅ Self-healing - Unchanged
✅ All existing dashboards - Working normally

---

## 📋 API Endpoints Available

### Get Topology Data
```
GET /admin/api/network-topology/
```
Returns nodes, edges, and statistics

### Get Network Statistics
```
GET /admin/api/network-topology-stats/
```
Returns health metrics and node counts

---

## 🧪 Quick Test

1. Open browser DevTools (F12)
2. Go to Network tab
3. Access `/admin/network-topology/`
4. Observe XHR requests to API endpoints
5. Watch statistics update in real-time

---

## 🐛 Troubleshooting

**Graph not showing?**
- Check browser console for errors
- Verify ClientNodeStatus has records
- Ensure vis.js CDN is accessible

**Auto-refresh not working?**
- Check auto-refresh checkbox
- Look for 403 Forbidden errors (authentication)
- Verify admin user permissions

**No client nodes showing?**
- Create ClientNodeStatus records
- Run: `python manage.py shell`
- Query: `from network_sim.models import ClientNodeStatus; print(ClientNodeStatus.objects.count())`

---

## 📞 Support

For issues or modifications:
1. Check NETWORK_TOPOLOGY_IMPLEMENTATION.md for detailed docs
2. Review inline comments in code
3. Check Django error logs
4. Verify database connections

---

## 🎉 You're All Set!

The network topology visualization is now active and ready to monitor your network in real-time!

**Access at:** `http://localhost:8000/admin/network-topology/`