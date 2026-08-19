# VBC Command Center - Deployment Ready ✅

**Date:** August 19, 2026  
**Status:** Both backend and frontend running successfully  
**Project:** CTS VBC (Value-Based Care) Hackathon Demo

---

## 🎯 Current Status

### ✅ Backend (FastAPI + PostgreSQL)
- **Running at:** http://127.0.0.1:8000
- **Swagger UI:** http://127.0.0.1:8000/docs
- **Database:** PostgreSQL connected successfully
- **Authentication:** JWT-based auth working
- **Python Version:** 3.14
- **Key Dependencies:** 
  - FastAPI
  - SQLAlchemy 2.0.36
  - psycopg 3.2.13
  - bcrypt 4.2.1 (compatible with passlib 1.7.4)
  - Pydantic v2

### ✅ Frontend (React + Vite)
- **Running at:** http://localhost:5173
- **Framework:** React 18.2.0
- **Router:** React Router v6
- **HTTP Client:** Axios 1.6.7
- **Build Tool:** Vite 5.1.4

---

## 🔐 Authentication Endpoints

### 1. Sign Up
**POST** `/auth/signup`

**Request:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "SecurePassword123!",
  "role": "ACO"
}
```

**Response (201):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "role": "ACO",
  "created_at": "2026-08-19T14:04:45.612805+05:30"
}
```

### 2. Login
**POST** `/auth/login`

**Request:**
```json
{
  "email": "john@example.com",
  "password": "SecurePassword123!"
}
```

**Response (200):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

### 3. Get Current User
**GET** `/auth/me`

**Headers:**
```
Authorization: Bearer eyJhbGciOiJIUzI1NiIs...
```

**Response (200):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "role": "ACO",
  "created_at": "2026-08-19T14:04:45.612805+05:30"
}
```

---

## 🚀 Quick Start Guide

### Start Backend
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

**Backend will be available at:** http://127.0.0.1:8000

### Start Frontend
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend
npm run dev
```

**Frontend will be available at:** http://localhost:5173

---

## 🧪 Testing the Complete Flow

### Manual Testing Steps

1. **Open Frontend:** http://localhost:5173
   - You should see the Login page

2. **Sign Up:**
   - Click "Don't have an account? Sign Up"
   - Fill in:
     - Name: Your Name
     - Email: yourname@example.com
     - Password: YourPassword123!
     - Confirm Password: YourPassword123!
     - Role: ACO or CMS
   - Click "Sign Up"
   - You should be redirected to Login

3. **Login:**
   - Enter your email and password
   - Click "Login"
   - You should be redirected to Home page

4. **Home Page:**
   - Should display: "Welcome, Your Name"
   - Should show your role and email
   - JWT token is stored in localStorage

5. **Logout:**
   - Click "Logout" button
   - Should redirect to Login
   - JWT token is removed from localStorage

6. **Protected Route Test:**
   - After logout, try accessing http://localhost:5173/home directly
   - Should be redirected to Login

### API Testing (PowerShell)

```powershell
# 1. Sign Up
$signupBody = @{
    name = "Test User"
    email = "testuser@example.com"
    password = "TestPassword123!"
    role = "ACO"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/auth/signup" -Method POST -Body $signupBody -ContentType "application/json"

# 2. Login
$loginBody = @{
    email = "testuser@example.com"
    password = "TestPassword123!"
} | ConvertTo-Json

$response = Invoke-RestMethod -Uri "http://127.0.0.1:8000/auth/login" -Method POST -Body $loginBody -ContentType "application/json"
$token = $response.access_token

# 3. Get Current User
$headers = @{ Authorization = "Bearer $token" }
Invoke-RestMethod -Uri "http://127.0.0.1:8000/auth/me" -Method GET -Headers $headers
```

---

## 📁 Project Structure

```
CTS_VBC/
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py              # FastAPI app with CORS
│   │   ├── database.py          # SQLAlchemy setup
│   │   ├── models.py            # User model
│   │   ├── schemas.py           # Pydantic schemas (v2)
│   │   └── auth.py              # Authentication logic
│   ├── venv/                    # Python virtual environment
│   ├── .env                     # Database + JWT config
│   └── requirements.txt         # Python dependencies
│
└── frontend/
    ├── src/
    │   ├── pages/
    │   │   ├── Login.jsx        # Login page
    │   │   ├── Signup.jsx       # Signup page
    │   │   └── Home.jsx         # Protected home page
    │   ├── context/
    │   │   └── AuthContext.jsx  # Auth state management
    │   ├── routes/
    │   │   └── ProtectedRoute.jsx # Route protection
    │   ├── services/
    │   │   └── api.js           # Axios + API config
    │   ├── App.jsx              # Main app component
    │   ├── main.jsx             # React entry point
    │   └── index.css            # Professional styling
    ├── package.json
    ├── vite.config.js           # Vite configuration
    ├── README.md
    └── SETUP_GUIDE.md
```

---

## 🎨 UI Design Features

- **Clean healthcare analytics theme**
- **Responsive centered authentication cards**
- **Professional color scheme:**
  - Primary: #2563eb (blue)
  - Success: #10b981 (green)
  - Error: #ef4444 (red)
  - Background: #f8fafc (light gray)
- **Loading states**
- **Error message display**
- **Form validation**
- **Password visibility toggle**

---

## 🔒 Security Features

### Backend
- ✅ Passwords hashed with bcrypt
- ✅ JWT tokens with expiration (30 minutes)
- ✅ Protected routes with Bearer token validation
- ✅ CORS configured for frontend origins
- ✅ Input validation with Pydantic v2
- ✅ SQL injection protection via SQLAlchemy ORM
- ✅ Environment variables for secrets

### Frontend
- ✅ JWT stored in localStorage
- ✅ Automatic Authorization header injection (axios interceptor)
- ✅ Protected routes with authentication checks
- ✅ Token validation via /auth/me
- ✅ Automatic logout on 401 responses
- ✅ Password confirmation validation
- ✅ Form input validation

---

## 🌐 CORS Configuration

**Backend (.env):**
```
CORS_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000,http://127.0.0.1:5173
```

**Frontend (vite.config.js):**
```javascript
proxy: {
  '/api': {
    target: 'http://127.0.0.1:8000',
    changeOrigin: true
  }
}
```

---

## ⚙️ Configuration Files

### Backend .env
```
DATABASE_URL=postgresql+psycopg://postgres:2006@localhost:5432/cts_vbc
SECRET_KEY=your_secret_key_here_change_this_in_production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
CORS_ORIGINS=http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000,http://127.0.0.1:5173
```

**⚠️ Important:** Change `SECRET_KEY` in production using:
```powershell
openssl rand -hex 32
```

### Frontend API Base URL
Located in `src/services/api.js`:
```javascript
const API_BASE_URL = 'http://127.0.0.1:8000';
```

---

## 📊 Database Schema

### Users Table
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    hashed_password VARCHAR NOT NULL,
    role VARCHAR NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

---

## 🐛 Troubleshooting

### Backend Issues

**Issue:** ModuleNotFoundError: No module named 'psycopg'  
**Solution:** Install psycopg 3
```powershell
cd backend
.\venv\Scripts\python.exe -m pip install "psycopg[binary]==3.2.13"
```

**Issue:** bcrypt 500 error  
**Solution:** Downgrade bcrypt to 4.2.1
```powershell
.\venv\Scripts\python.exe -m pip install "bcrypt==4.2.1"
```

**Issue:** Pydantic validation errors  
**Solution:** Updated to Pydantic v2 syntax (`model_config` instead of `class Config`)

### Frontend Issues

**Issue:** CORS errors  
**Solution:** Verify `CORS_ORIGINS` in backend `.env` includes frontend URL

**Issue:** 401 on /auth/me  
**Solution:** Check JWT token is being sent in Authorization header

**Issue:** Redirect loop  
**Solution:** Verify localStorage token is valid and /auth/me returns 200

---

## 📝 API Testing with Swagger

1. Open: http://127.0.0.1:8000/docs
2. Test POST /auth/login
3. Copy the `access_token` from response
4. Click "Authorize" button (top right)
5. Enter: `Bearer <your_access_token>`
6. Click "Authorize"
7. Test GET /auth/me (now authenticated)

---

## 🚢 Deployment Notes

### AWS Deployment (Target)
- **Platform:** Amazon Linux 2023
- **Database:** AWS RDS PostgreSQL
- **Backend:** FastAPI with Uvicorn
- **Frontend:** Static build deployed to S3 + CloudFront

### Production Checklist
- [ ] Generate secure SECRET_KEY
- [ ] Update DATABASE_URL for AWS RDS
- [ ] Update CORS_ORIGINS with production frontend URL
- [ ] Update frontend API_BASE_URL to production backend
- [ ] Enable HTTPS
- [ ] Set up environment variables in AWS
- [ ] Configure security groups
- [ ] Set up database backups
- [ ] Enable logging and monitoring
- [ ] Test authentication flow end-to-end

---

## 📚 Additional Documentation

- **Frontend Setup:** `frontend/SETUP_GUIDE.md`
- **Frontend Implementation:** `frontend/FRONTEND_IMPLEMENTATION_SUMMARY.md`
- **Backend API:** http://127.0.0.1:8000/docs (Swagger UI)

---

## ✅ Verification Status

| Component | Status | Notes |
|-----------|--------|-------|
| Backend Running | ✅ | http://127.0.0.1:8000 |
| Frontend Running | ✅ | http://localhost:5173 |
| PostgreSQL Connected | ✅ | Local database |
| Signup API | ✅ | POST /auth/signup |
| Login API | ✅ | POST /auth/login |
| Get User API | ✅ | GET /auth/me |
| JWT Authentication | ✅ | Bearer token working |
| CORS | ✅ | Frontend ↔ Backend |
| Protected Routes | ✅ | Redirects to login |
| Logout | ✅ | Clears token |
| Form Validation | ✅ | Frontend + Backend |
| Error Handling | ✅ | User-friendly messages |

---

## 🎯 Next Steps

This is a **frontend-backend integration demo** focusing on authentication only.

The actual **VBC analytics dashboard** features will be built in the next phase:
- Claims processing analytics
- Quality measures tracking
- ACO performance metrics
- CMS reporting dashboards

---

**Project Status:** ✅ **READY FOR DEMO**

Both backend and frontend are running successfully with complete authentication flow working end-to-end.
