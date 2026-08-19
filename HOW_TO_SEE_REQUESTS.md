# How to See Backend Request Logs 🔍

## 🎯 Problem

You're not seeing HTTP request logs in your backend terminal because there might be multiple backend processes running, and requests are going to a different one.

---

## ✅ Simple Solution (3 Steps)

### Step 1: Close Your Current Backend

In your backend terminal, press **Ctrl+C** to stop it.

### Step 2: Run the Restart Script

```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\restart-backend.ps1
```

This script will:
- ✅ Find and stop ALL processes on port 8000
- ✅ Wait for ports to free up
- ✅ Start a fresh backend
- ✅ You'll see request logs in THIS terminal

### Step 3: Test It!

1. **Keep this terminal visible**
2. **Open browser:** http://localhost:5173
3. **Sign up a new user**
4. **Watch this terminal** - You'll see:

```
================================================================================
🔵 [2026-08-19 15:50:12] Incoming Request
================================================================================
Method: POST
Path: /auth/signup
Client: 127.0.0.1:54321
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)...
✅ Status: 201
⏱️  Processing Time: 0.234s
================================================================================
```

---

## 🔍 Alternative: Manual Method

If the script doesn't work:

### 1. Stop Current Backend
```powershell
# Press Ctrl+C in backend terminal
```

### 2. Kill ALL Python Processes
```powershell
# Find Python processes
Get-Process python

# Kill all of them (replace PIDs)
Stop-Process -Id 12452 -Force
Stop-Process -Id 26124 -Force
```

### 3. Verify Port is Free
```powershell
netstat -ano | Select-String ":8000"
# Should return nothing
```

### 4. Start Fresh Backend
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
uvicorn app.main:app --reload
```

---

## 📊 What You Should See

### On Startup:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [XXXXX] using WatchFiles
INFO:app.database:Database configuration loaded successfully
INFO:     Started server process [XXXXX]
INFO:     Waiting for application startup.
✅ Database tables created successfully
🚀 Backend is ready to receive requests!
📍 Listening on: http://127.0.0.1:8000
📚 Swagger UI: http://127.0.0.1:8000/docs

INFO:     Application startup complete.
```

### When User Signs Up:
```
================================================================================
🔵 [2026-08-19 15:50:12] Incoming Request
================================================================================
Method: POST
Path: /auth/signup
Client: 127.0.0.1:54321
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit...
✅ Status: 201
⏱️  Processing Time: 0.234s
================================================================================
```

### When User Logs In:
```
================================================================================
🔵 [2026-08-19 15:50:25] Incoming Request
================================================================================
Method: POST
Path: /auth/login
Client: 127.0.0.1:54322
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit...
✅ Status: 200
⏱️  Processing Time: 0.189s
================================================================================
```

### When User Opens Home Page:
```
================================================================================
🔵 [2026-08-19 15:50:26] Incoming Request
================================================================================
Method: GET
Path: /auth/me
Client: 127.0.0.1:54323
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit...
✅ Status: 200
⏱️  Processing Time: 0.045s
================================================================================
```

---

## 🎯 Status Code Guide

| Code | Emoji | Meaning | When It Appears |
|------|-------|---------|----------------|
| 200 | ✅ | OK | Login, Get user profile |
| 201 | ✅ | Created | Successful signup |
| 401 | ❌ | Unauthorized | Wrong password |
| 409 | ❌ | Conflict | Email already exists |
| 500 | ❌ | Server Error | Backend error |

---

## 🐛 Troubleshooting

### Problem: Still No Logs

**Check if you're watching the right terminal:**
```powershell
# Check which Python process is YOURS
Get-Process python | Select-Object Id, StartTime
```

The one with the most recent StartTime is yours.

### Problem: "Port Already in Use"

```powershell
# Force kill everything on port 8000
netstat -ano | Select-String ":8000" | ForEach-Object {
    $pid = ($_ -split '\s+')[-1]
    Stop-Process -Id $pid -Force -ErrorAction SilentlyContinue
}

# Wait and restart
Start-Sleep -Seconds 3
uvicorn app.main:app --reload
```

### Problem: Process Won't Die

**Nuclear option - restart your PowerShell:**
1. Close ALL PowerShell windows
2. Open NEW PowerShell
3. Run:
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\restart-backend.ps1
```

---

## ✅ Quick Test Commands

### Test GET Request
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/"
# Check terminal for request log
```

### Test Signup
```powershell
$user = @{
    name = "Test User"
    email = "test@log.com"
    password = "Test123!"
    role = "ACO"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/auth/signup" -Method POST -Body $user -ContentType "application/json"
# Check terminal for POST /auth/signup log
```

---

## 📋 Summary

1. ✅ Backend has logging enabled (main.py updated)
2. ✅ Use `restart-backend.ps1` to cleanly start
3. ✅ Every request will show in terminal with:
   - 🔵 Timestamp
   - Method (POST, GET)
   - Path (/auth/signup, /auth/login, /auth/me)
   - Client IP
   - ✅/❌ Status code
   - ⏱️ Processing time

**Now try it! Run the restart script and sign up on the website!** 🚀
