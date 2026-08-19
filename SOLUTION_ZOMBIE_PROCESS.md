# Solution: Zombie Process on Port 8000 🧟

## 🎯 Problem

Process 26124 shows in `netstat` but doesn't actually exist. This is a **stale TCP connection** or **zombie process**.

```
netstat shows: PID 26124 on port 8000
Get-Process: No process with ID 26124
```

---

## ✅ Solution 1: Use Port 8001 (QUICKEST!)

Since port 8000 has a ghost process, just use port 8001!

### Step 1: Start Backend on Port 8001
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\START_ON_PORT_8001.ps1
```

**OR manually:**
```powershell
uvicorn app.main:app --reload --port 8001
```

### Step 2: Update Frontend API URL

**File:** `frontend/src/services/api.js`

**Change Line 4:**
```javascript
// From:
const API_BASE_URL = 'http://127.0.0.1:8000';

// To:
const API_BASE_URL = 'http://127.0.0.1:8001';
```

### Step 3: Test It!

Backend: http://127.0.0.1:8001
Frontend: http://localhost:5173

**Now ALL requests will show in your backend terminal!**

---

## ✅ Solution 2: Wait and Retry (5-10 minutes)

The stale connection will eventually time out.

```powershell
# Wait 5 minutes, then try:
uvicorn app.main:app --reload
```

---

## ✅ Solution 3: Restart Your Computer (NUCLEAR)

Guaranteed to clear all stale connections:

1. Save all work
2. Restart Windows
3. After restart:
   ```powershell
   cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
   uvicorn app.main:app --reload
   ```

---

## ✅ Solution 4: Use Resource Monitor (Advanced)

1. Press **Win + R**
2. Type: `resmon`
3. Click **Network** tab
4. Click **Listening Ports**
5. Find port 8000
6. Right-click → **End Process**

---

## 🚀 RECOMMENDED: Use Port 8001 Now

**This is the fastest solution!**

### Backend (Terminal 1):
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
uvicorn app.main:app --reload --port 8001
```

You'll see:
```
INFO:     Uvicorn running on http://127.0.0.1:8001 (Press CTRL+C to quit)
✅ Database tables created successfully
🚀 Backend is ready to receive requests!
📍 Listening on: http://127.0.0.1:8001
```

### Frontend API Update:

**File:** `C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend\src\services\api.js`

**Line 4:**
```javascript
const API_BASE_URL = 'http://127.0.0.1:8001';
```

Save the file - Vite will auto-reload!

### Test It:

**Open new PowerShell:**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8001/"
```

**Check your backend terminal** - you'll see:
```
================================================================================
[timestamp] Incoming Request
================================================================================
Method: GET
Path: /
Client: 127.0.0.1:xxxxx
✅ Status: 200
⏱️  Processing Time: 0.012s
================================================================================
```

---

## 🎯 Quick Commands

### Start on Port 8001:
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
uvicorn app.main:app --reload --port 8001
```

### Update Frontend (PowerShell):
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend\src\services
(Get-Content api.js) -replace 'http://127.0.0.1:8000', 'http://127.0.0.1:8001' | Set-Content api.js
```

### Test:
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8001/"
```

---

## ✅ Why Port 8001 Works

- Port 8000 has a zombie/stale connection
- Port 8001 is completely free
- Everything works the same, just different port number
- You'll IMMEDIATELY see request logs

---

## 📊 What You'll See

```
(venv) PS> uvicorn app.main:app --reload --port 8001

INFO:     Uvicorn running on http://127.0.0.1:8001 (Press CTRL+C to quit)
✅ Database tables created successfully
🚀 Backend is ready to receive requests!
📍 Listening on: http://127.0.0.1:8001
INFO:     Application startup complete.

================================================================================
[2026-08-19 16:15:23] Incoming Request
================================================================================
Method: GET
Path: /
Client: 127.0.0.1:54892
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)...
✅ Status: 200
⏱️  Processing Time: 0.012s
================================================================================
```

**THIS WILL WORK!** 🎉

---

**Try Solution 1 (Port 8001) right now - it's the fastest!**
