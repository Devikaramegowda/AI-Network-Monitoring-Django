# ⏱️ Self-Healing Timeline - Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Start Django Server
```bash
cd "c:\Users\DELL\Desktop\self heal network - Copy3 ip conflict - Copy\cn_exam_network"
python manage.py runserver
```

### Step 2: Access the Timeline
```
http://localhost:8000/admin/self-healing-timeline/
```

Or click **"⏱️ Self-Healing Timeline"** button on the admin dashboard

### Step 3: View Real Recovery Events
The timeline displays actual events from your network:
- 🔴 Node failures
- ⏱️ Heartbeat timeouts
- 💚 Heartbeat restoration
- ✅ Recovery events
- 🟢 Active nodes

---

## 📊 What You'll See

### Summary Statistics
- **Total Events** - All recovery events recorded
- **Failures Detected** - Node failures in timeline
- **Recoveries Completed** - Successful recoveries
- **Active Nodes** - Currently healthy nodes

### Timeline Events
Each event shows:
- **Timestamp** - When it occurred (HH:MM:SS format)
- **Status Badge** - Event type with color coding
- **Severity** - CRITICAL/HIGH/MEDIUM/LOW
- **Client Name** - Student/node identifier
- **IP Address** - Node IP address
- **Description** - Event details

---

## 🎨 Color Legend

```
🔴 RED           → Node Failure / Critical
🟠 ORANGE        → Heartbeat Timeout / Warning
🔵 BLUE          → Heartbeat Restored / Info
🟢 GREEN         → Active / Healthy / Success
```

---

## ⚙️ Features

### ✅ Real-Time Updates
- Auto-refresh every 3 seconds
- Toggle on/off with checkbox
- Live statistics update

### ✅ Real Data Only
- 100% from ClientNodeStatus model
- Real NetworkEvent records
- Actual heartbeat monitoring data
- NO fake/sample events

### ✅ Professional UI
- Bootstrap responsive design
- Color-coded indicators
- Smooth animations
- Mobile-friendly layout

---

## 🎯 Understanding Events

### Event Type: FAILURE (Red)
**When:** Node becomes unresponsive
**Source:** ClientNodeStatus.failure_detected_at
**Shows:** 🔴 Red indicator

### Event Type: HEARTBEAT_TIMEOUT (Orange)
**When:** No heartbeat received within timeout period
**Source:** heartbeat_timeout_seconds comparison
**Shows:** ⏱️ Orange indicator

### Event Type: HEARTBEAT_RESTORED (Blue)
**When:** Heartbeat signal restored
**Source:** last_heartbeat updated
**Shows:** 💚 Blue indicator

### Event Type: RECOVERY (Green)
**When:** Node status changed to ACTIVE
**Source:** NetworkEvent.RECOVERY
**Shows:** ✅ Green indicator

### Event Type: ACTIVE (Green)
**When:** Node is healthy and connected
**Source:** ClientNodeStatus.status = ACTIVE
**Shows:** 🟢 Green indicator

---

## 📋 Real Data Sources

**ClientNodeStatus Model**
- Node failure tracking
- Heartbeat monitoring
- Status changes
- Activity timestamps

**NetworkEvent Model**
- NODE_FAILURE events
- RECOVERY events
- Event severity
- Event descriptions

**Heartbeat Records**
- Last heartbeat timestamp
- Timeout detection
- Connection health

---

## 🔧 Customization

### Change Auto-Refresh Interval
Edit `templates/admin_panel/self_healing_timeline.html`:
```javascript
TIMELINE_CONFIG.autoRefreshInterval = 5000;  // 5 seconds (default 3000ms)
```

### Add Event Filtering
Modify `get_recovery_timeline_events()` in `views.py` to filter by:
- Event type
- Severity level
- Time period
- Client/node name

---

## 🐛 Troubleshooting

**Timeline not loading?**
- Check if you're logged in as admin
- Verify URL: http://localhost:8000/admin/self-healing-timeline/
- Check browser console for errors (F12)

**No events showing?**
- Network may be operating normally
- Events appear only when:
  - Nodes fail or recover
  - Heartbeats timeout/restore
  - Status changes occur
- Check Network Monitoring section for current status

**Auto-refresh not working?**
- Verify checkbox is checked
- Check browser console
- Verify admin permissions

**Events seem outdated?**
- Click the auto-refresh checkbox to restart updates
- Manually refresh page (F5)
- Events update every 3 seconds

---

## 💡 Understanding the Data

### Real vs. Synthetic
- ✅ **REAL:** All events from actual backend monitoring
- ❌ **NOT Real:** No hardcoded/fake/sample data
- ✅ **Live:** Data reflects current network state
- ✅ **Accurate:** Timestamps match event occurrence

### Event Generation
Events are created by:
1. **Node Monitoring System** - Detects status changes
2. **Heartbeat Monitor** - Tracks connection health
3. **Admin Actions** - Manual disconnect events
4. **Network Events** - Recorded failures/recoveries

---

## 🎓 Example Scenarios

### Scenario 1: Normal Operation
```
🟢 Student Connected and Active
   IP: 192.168.1.10
   Status: Active
   Duration: 45 minutes
```

### Scenario 2: Node Failure
```
🔴 Node Failure Detected
   Student: alice
   IP: 192.168.1.5
   Severity: HIGH
   Time: 10:12
   ↓
⏱️ Heartbeat Timeout
   Student: alice
   Status: No signal for 30+ seconds
   ↓
💚 Heartbeat Restored
   Student: alice
   Connection re-established
   ↓
✅ Recovery Completed
   Student: alice
   Status: Back to Active
```

### Scenario 3: Extended Downtime
```
🔴 Node Failure Detected (10:12)
   ↓
⏱️ Heartbeat Timeout (10:13)
   ↓
⏱️ Timeout Continues (10:14-10:19)
   ↓
💚 Heartbeat Restored (10:20)
   ↓
🟢 Active (10:21+)
```

---

## ✨ Key Features

✅ **Zero Configuration** - Works out of the box
✅ **Automatic** - Real events generated automatically
✅ **Live** - Updates every 3 seconds
✅ **Detailed** - Shows all recovery information
✅ **Professional** - Bootstrap responsive design
✅ **Safe** - No backend disruption
✅ **Real** - 100% actual network data

---

## 📞 Quick Links

- **Timeline URL:** http://localhost:8000/admin/self-healing-timeline/
- **Dashboard:** http://localhost:8000/admin/dashboard/
- **Network Monitoring:** http://localhost:8000/admin/network-monitoring/
- **Login:** http://localhost:8000/admin/

**Admin Credentials:**
- Username: admin
- Password: adminpass

---

## 🎉 You're Ready!

The Self-Healing Timeline is now active and displaying real network recovery events from your backend monitoring system!

**Start exploring:** http://localhost:8000/admin/self-healing-timeline/