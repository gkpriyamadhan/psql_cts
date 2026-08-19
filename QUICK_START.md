# VBC Command Center - Quick Start ⚡

## Start Development Servers

### Terminal 1 - Backend
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload
```
**Backend URL:** http://127.0.0.1:8000  
**Swagger UI:** http://127.0.0.1:8000/docs

### Terminal 2 - Frontend
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend
npm run dev
```
**Frontend URL:** http://localhost:5173

---

## Test the Authentication Flow

1. **Open browser:** http://localhost:5173
2. **Click:** "Don't have an account? Sign Up"
3. **Fill form:**
   - Name: Your Name
   - Email: test@example.com
   - Password: Password123!
   - Confirm Password: Password123!
   - Role: ACO
4. **Click:** Sign Up
5. **Login** with your credentials
6. **Home page** displays your name, email, and role
7. **Click Logout** to end session

---

## Quick API Test

```powershell
# Signup
$body = @{
    name = "API Test User"
    email = "apitest@example.com"
    password = "Test123!"
    role = "CMS"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/auth/signup" -Method POST -Body $body -ContentType "application/json"

# Login and get token
$login = @{
    email = "apitest@example.com"
    password = "Test123!"
} | ConvertTo-Json

$token = (Invoke-RestMethod -Uri "http://127.0.0.1:8000/auth/login" -Method POST -Body $login -ContentType "application/json").access_token

# Get current user
$headers = @{ Authorization = "Bearer $token" }
Invoke-RestMethod -Uri "http://127.0.0.1:8000/auth/me" -Method GET -Headers $headers
```

---

## Project URLs

| Service | URL | Description |
|---------|-----|-------------|
| Frontend | http://localhost:5173 | React App |
| Backend | http://127.0.0.1:8000 | FastAPI Server |
| Swagger UI | http://127.0.0.1:8000/docs | API Documentation |
| ReDoc | http://127.0.0.1:8000/redoc | Alternative API Docs |

---

## Available Roles

- **ACO** (Accountable Care Organization)
- **CMS** (Centers for Medicare & Medicaid Services)

---

## Common Commands

### Backend
```powershell
# Start server
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload

# Install dependencies
.\venv\Scripts\python.exe -m pip install -r requirements.txt

# Check psycopg version
.\venv\Scripts\python.exe -c "import psycopg; print(psycopg.__version__)"
```

### Frontend
```powershell
# Start dev server
npm run dev

# Install dependencies
npm install

# Build for production
npm run build

# Preview production build
npm run preview
```

---

## File Locations

| File | Path | Purpose |
|------|------|---------|
| Backend config | `backend/.env` | Database, JWT, CORS |
| Frontend API | `frontend/src/services/api.js` | Backend URL |
| Auth context | `frontend/src/context/AuthContext.jsx` | Auth state |
| Login page | `frontend/src/pages/Login.jsx` | Login UI |
| Signup page | `frontend/src/pages/Signup.jsx` | Signup UI |
| Home page | `frontend/src/pages/Home.jsx` | Protected page |

---

## Troubleshooting

### Backend won't start
```powershell
cd backend
.\venv\Scripts\python.exe -c "import psycopg; print('OK')"
```
If error: reinstall psycopg
```powershell
.\venv\Scripts\python.exe -m pip install "psycopg[binary]==3.2.13"
```

### Frontend shows CORS error
Check `backend/.env` has:
```
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

### Can't login after signup
1. Check backend terminal for errors
2. Open browser DevTools → Network tab
3. Check POST /auth/login response
4. Verify email/password match

### Home page shows "Loading..."
1. Open browser DevTools → Console
2. Check for errors
3. Verify GET /auth/me returns 200
4. Check localStorage has 'access_token'

---

## Stop Servers

Press **Ctrl+C** in each terminal window

---

**Status:** ✅ Both servers running and tested successfully!
