# Why You Don't See Request Logs in Backend Terminal 🔍

## 🎯 Problem Identified

**Issue:** You see data in pgAdmin but no HTTP request logs in your terminal.

**Root Cause:** Multiple backend instances were running on port 8000. The old instance (PID 26124) was handling requests while you were watching the newer instance (PID 12452).

---

## 🔥 Solution: Add Request Logging to FastAPI

Let me add logging middleware so you can see every request that hits your backend!

---

## 📝 Step 1: Update main.py with Request Logging

Add this to your `backend/app/main.py`:

```python
from fastapi import FastAPI, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.database import get_db, test_connection, Base, engine
from app.routes.auth_routes import router as auth_router
from app.models import User
import os
import time
from datetime import datetime

app = FastAPI(
    title="VBC Contract Performance Command Center",
    description="CTS Hackathon Backend API",
    version="1.0.0",
)

# CORS Configuration
allowed_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ⭐ ADD THIS: Request Logging Middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log all incoming HTTP requests with timestamp and details"""
    start_time = time.time()
    
    # Log request
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n{'='*80}")
    print(f"🔵 [{timestamp}] Incoming Request")
    print(f"{'='*80}")
    print(f"Method: {request.method}")
    print(f"Path: {request.url.path}")
    print(f"Client: {request.client.host}:{request.client.port}")
    print(f"User-Agent: {request.headers.get('user-agent', 'Unknown')}")
    
    # Process request
    response = await call_next(request)
    
    # Calculate processing time
    process_time = time.time() - start_time
    
    # Log response
    status_emoji = "✅" if response.status_code < 400 else "❌"
    print(f"{status_emoji} Status: {response.status_code}")
    print(f"⏱️  Processing Time: {process_time:.3f}s")
    print(f"{'='*80}\n")
    
    return response


# Create database tables on startup
@app.on_event("startup")
def on_startup():
    """Run on application startup"""
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully")
    print("🚀 Backend is ready to receive requests!")
    print(f"📍 Listening on: http://127.0.0.1:8000")
    print(f"📚 Swagger UI: http://127.0.0.1:8000/docs")


# Include authentication routes
app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "message": "VBC Command Center API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/db-test")
def database_test():
    """Test database connectivity"""
    connection_ok = test_connection()
    
    if connection_ok:
        return {
            "status": "success",
            "message": "Database connection successful",
            "database": "PostgreSQL",
            "connection": "active"
        }
    else:
        return {
            "status": "error",
            "message": "Database connection failed",
            "database": "PostgreSQL",
            "connection": "failed"
        }


@app.get("/db-session-test")
def database_session_test(db: Session = Depends(get_db)):
    """Test database session"""
    try:
        from sqlalchemy import text
        result = db.execute(text("SELECT current_database(), version()"))
        row = result.fetchone()
        
        return {
            "status": "success",
            "message": "Database session test successful",
            "current_database": row[0],
            "postgres_version": row[1][:50] + "..."
        }
    except Exception as e:
        return {
            "status": "error",
            "message": "Database session test failed",
            "error": str(e)
        }
```

---

## 🎯 What You'll See After This Change

### Before (No logs):
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
✅ Database tables created successfully
INFO:     Application startup complete.

[Nothing when user signs up]
```

### After (With detailed logs):
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
✅ Database tables created successfully
🚀 Backend is ready to receive requests!
📍 Listening on: http://127.0.0.1:8000
📚 Swagger UI: http://127.0.0.1:8000/docs
INFO:     Application startup complete.

================================================================================
🔵 [2026-08-19 15:30:45] Incoming Request
================================================================================
Method: POST
Path: /auth/signup
Client: 127.0.0.1:54321
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)...
✅ Status: 201
⏱️  Processing Time: 0.234s
================================================================================

================================================================================
🔵 [2026-08-19 15:31:02] Incoming Request
================================================================================
Method: POST
Path: /auth/login
Client: 127.0.0.1:54322
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)...
✅ Status: 200
⏱️  Processing Time: 0.189s
================================================================================

================================================================================
🔵 [2026-08-19 15:31:03] Incoming Request
================================================================================
Method: GET
Path: /auth/me
Client: 127.0.0.1:54323
User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64)...
✅ Status: 200
⏱️  Processing Time: 0.045s
================================================================================
```

---

## 🚀 How to Apply This Fix

### Step 1: Stop ALL Backend Instances

```powershell
# Find all Python processes on port 8000
netstat -ano | Select-String ":8000"

# Stop them (replace PIDs with actual numbers)
taskkill /F /PID 12452
taskkill /F /PID 26124
```

### Step 2: Update main.py

Replace your `backend/app/main.py` with the code above (includes logging middleware).

### Step 3: Start Backend (Only Once!)

```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\venv\Scripts\activate
uvicorn app.main:app --reload
```

### Step 4: Test It

1. **Open frontend:** http://localhost:5173
2. **Sign up a new user**
3. **Check backend terminal** - You'll see detailed request logs!

---

## 🔍 Alternative: Check Uvicorn Logs

If you don't want to add middleware, you can enable Uvicorn's access logs:

```powershell
uvicorn app.main:app --reload --log-level debug
```

Or with access log format:

```powershell
uvicorn app.main:app --reload --access-log
```

---

## 🎯 Why This Happened

### Multiple Backend Instances

When you run `uvicorn app.main:app --reload` multiple times:
- ✅ First instance binds to port 8000 successfully
- ❌ Second instance FAILS to bind (port already in use)
- 🤔 But Uvicorn doesn't show clear error
- 🎭 Frontend connects to the FIRST (old) instance
- 👀 You're watching the SECOND (inactive) instance

### Solution

**Always check if backend is already running before starting:**

```powershell
# Check if port 8000 is in use
netstat -ano | Select-String ":8000"

# If something is there, stop it first
taskkill /F /PID <process_id>

# Then start your backend
uvicorn app.main:app --reload
```

---

## 📊 Process Management Script

Create this PowerShell script to manage your backend:

```powershell
# restart-backend.ps1

# Stop any existing backend on port 8000
$procs = netstat -ano | Select-String ":8000" | Select-String "LISTENING"
if ($procs) {
    Write-Output "⚠️  Backend already running, stopping..."
    $pids = $procs | ForEach-Object { ($_ -split '\s+')[-1] } | Select-Object -Unique
    foreach ($pid in $pids) {
        Write-Output "Stopping process $pid"
        taskkill /F /PID $pid
    }
    Start-Sleep -Seconds 2
}

Write-Output "🚀 Starting backend..."
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

**Usage:**
```powershell
.\restart-backend.ps1
```

---

## ✅ Verification Checklist

After applying the fix:

- [ ] Stop all old backend instances
- [ ] Update main.py with logging middleware
- [ ] Start backend (only one instance)
- [ ] Open frontend and sign up
- [ ] See detailed request logs in terminal
- [ ] Verify status codes (201 for signup, 200 for login)
- [ ] Check processing times

---

## 🎯 Expected Output

```
🔵 [2026-08-19 15:30:45] Incoming Request
================================================================================
Method: POST
Path: /auth/signup
Client: 127.0.0.1:54321
✅ Status: 201       ← Success!
⏱️  Processing Time: 0.234s
================================================================================
```

**Status Codes:**
- ✅ 200: OK (Login, Get User)
- ✅ 201: Created (Signup)
- ❌ 401: Unauthorized (Wrong password)
- ❌ 409: Conflict (Email already exists)

---

**Now you'll see EVERY request that hits your backend!** 🎉
