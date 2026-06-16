# AI Analysis Panel - Quick Start Guide

## 🚀 Get Started (3 Steps)

### Step 1: Start Django Server
```bash
cd "c:\Users\DELL\Desktop\self heal network - Copy3 ip conflict - Copy\cn_exam_network"
python manage.py runserver
```

### Step 2: Access the AI Analysis Panel

**Option A - From Dashboard:**
1. Login to admin panel
2. Click **"🤖 AI Analysis"** button

**Option B - Direct URL:**
```
http://localhost:8000/admin/ai-analysis/
```

### Step 3: View AI Predictions

You'll see:
- **Risk Level** - Prediction (LOW/MEDIUM/HIGH)
- **Confidence** - How confident the AI is
- **AI Reasoning** - Why this prediction was made
- **Contributing Factors** - What metrics led to prediction
- **Real Metrics** - Current network values
- **Node Health** - Status of connected nodes

---

## 🎨 Color Coding

```
🟢 GREEN  → LOW RISK       (Network healthy)
🟠 ORANGE → MEDIUM RISK    (Monitor performance)
🔴 RED    → HIGH RISK      (Congestion detected)
```

---

## 📊 What You'll See

### **Risk Prediction Card**
Shows the AI's current assessment with confidence percentage

### **Contributing Factors**
Lists what caused this prediction:
- High Request Frequency
- Too Many Connected Clients
- Looping Behavior Detected
- High Network Latency
- Node Failures
- Rapid Growth in Connections
- Unstable Heartbeats

Each factor shows:
- The actual metric value
- Why it matters
- Its severity level

### **Real Network Metrics**
Display actual numbers from your network:
- Requests per second
- Active clients
- Looping patterns
- Latency in milliseconds
- Failed nodes
- Bandwidth usage

### **Node Health**
Count of nodes in each status:
- Active (green) - Working normally
- Inactive (orange) - Connected but idle
- Failed (red) - Not responding
- Total - All registered nodes

---

## ⚙️ Auto-Refresh

The dashboard updates automatically every 3 seconds.

**To disable auto-refresh:**
- Uncheck the "Auto Refresh" checkbox

**To enable again:**
- Check the checkbox

---

## 🎯 Understanding Predictions

### LOW RISK
- Few contributing factors
- All metrics within normal range
- Network operating efficiently
- No action needed

### MEDIUM RISK
- Some contributing factors present
- 1-2 metrics above threshold
- Monitor performance
- Consider optimization

### HIGH RISK
- Multiple contributing factors
- Several metrics above threshold
- Network under stress
- Action recommended

---

## 💡 How AI Explains Predictions

The system uses **REAL backend metrics** to explain why it made a prediction:

**Example 1: HIGH RISK**
```
Metric: 8 clients connected (threshold: 5)
Metric: 500ms latency (normal: <100ms)
Metric: 25% repeated requests (threshold: 10%)

AI Reasoning:
"🔴 HIGH RISK: Network congestion predicted.
Critical issues: Looping Behavior Detected, Increased Latency.
System is under stress with 3 warning(s)."
```

**Example 2: LOW RISK**
```
All metrics within normal ranges

AI Reasoning:
"🟢 LOW RISK: Network operating normally.
No significant congestion predicted."
```

---

## 🔧 Customization

### Change Auto-Refresh Interval
Edit `templates/admin_panel/ai_analysis_panel.html`:
```javascript
AI_CONFIG.refreshInterval = 5000;  // Change to 5 seconds
```

### Change Risk Thresholds
Edit `network_sim/ai_congestion_predictor.py`:
```python
CONGESTION_THRESHOLD = 5          # Clients
LOOPING_THRESHOLD = 15            # Requests per 10s
TRAFFIC_GROWTH_THRESHOLD = 1.3    # 30% growth
```

---

## 📋 What Is Real & What Isn't

✅ **REAL DATA**
- All metric values (requests/sec, clients, etc.)
- Node status information
- Prediction from ML model
- Confidence score
- Network events

❌ **NOT REAL**
- Contributing factor explanations are GENERATED (but from real metrics)
- AI reasoning is COMPOSED (but based on actual factors)
- Anomaly explanations are DERIVED (but from real patterns)

**Important:** All explanations reference actual metric values, not hardcoded messages.

---

## 🚨 Key Metrics Explained

| Metric | What It Is | Why It Matters |
|--------|-----------|----------------|
| Requests/Sec | How many API calls per second | High rate → congestion risk |
| Active Clients | Connected student devices | More clients → more load |
| Looping Freq | % of repeated requests | Repetition → possible attack/bug |
| Avg Latency | Network response time in ms | High latency → performance issue |
| Failed Nodes | Disconnected devices | Failures → stability issue |
| Bandwidth | Network traffic volume | High usage → congestion |

---

## 🔍 Example Scenarios

### Scenario 1: All Normal
```
Risk: LOW (Green)
Factors: None
Explanation: Network operating normally. 
             No significant congestion predicted.
```

### Scenario 2: Too Many Clients
```
Risk: MEDIUM (Orange)
Factor: High Client Connection Count (8 clients)
Explanation: 8 clients connected, exceeding normal capacity.
             Monitor performance.
```

### Scenario 3: Multiple Issues
```
Risk: HIGH (Red)
Factors:
  1. High Request Frequency (2.5 req/sec)
  2. High Client Count (12 clients)
  3. Looping Behavior (35% repeated)
Explanation: System under stress. Multiple warning indicators detected.
             Recommend immediate investigation.
```

---

## ✨ Features

✅ Real-time prediction updates
✅ Automatic AJAX refresh every 3 seconds
✅ Confidence scores for each prediction
✅ Detailed explanations for each factor
✅ Color-coded risk indicators
✅ Real network metrics display
✅ Node health monitoring
✅ Professional UI design
✅ Mobile-responsive layout
✅ Toggle auto-refresh

---

## 🐛 Troubleshooting

**Panel not loading?**
- Check browser console for errors (F12)
- Verify admin login is active
- Ensure API endpoint is accessible

**No risk factors showing?**
- Network may be operating normally
- Check if any clients are connected
- View actual metrics below

**Auto-refresh not working?**
- Verify checkbox is checked
- Check browser console
- Confirm admin permissions

**Metrics showing zeros?**
- May be normal if low activity
- Check Network Monitoring for comparison
- Try toggling auto-refresh

---

## 📞 Support

For issues:
1. Check AI_ANALYSIS_IMPLEMENTATION.md for detailed docs
2. Review inline code comments
3. Check Django error logs
4. Verify database connectivity

---

## 🎉 You're Ready!

The AI Analysis Panel is now active and ready to explain network congestion predictions!

**Access at:** `http://localhost:8000/admin/ai-analysis/`

**Dashboard Button:** Click "🤖 AI Analysis"