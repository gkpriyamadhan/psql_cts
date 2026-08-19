# ⚡ Quick Start - Authentication System

## 🚀 Run These Commands (In Order)

### 1. Navigate to backend
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
```

### 2. Install dependencies
```powershell
pip install -r requirements.txt
```

### 3. Configure .env file
Open `.env` and update:
```env
DATABASE_URL=postgresql+psycopg://postgres:YOUR_PASSWORD@localhost:5432/vbc_db
SECRET_KEY=my_secret_key_for_development
```

### 4. Start server
```powershell
uvicorn app.main:app --reload
```

**Expected:** See "✅ Database tables created successfully"

### 5. Open Swagger UI
```
http://127.0.0.1:8000/docs
```

---

## 🧪 Quick Test (3 Steps)

### Step 1: Signup (POST /auth/signup)
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123",
  "role": "ACO"
}
```
✅ Returns user info

### Step 2: Login (POST /auth/login)
```json
{
  "email": "john@example.com",
  "password": "password123"
}
```
✅ Returns access_token (copy it!)

### Step 3: Get User Info (GET /auth/me)
1. Click "Authorize" 🔒 button
2. Enter: `Bearer YOUR_TOKEN`
3. Try GET /auth/me

✅ Returns your user info

---

## 📋 All Endpoints

| Endpoint | Method | Auth? | Description |
|----------|--------|-------|-------------|
| `/` | GET | No | Root |
| `/health` | GET | No | Health check |
| `/db-test` | GET | No | Test database |
| `/db-session-test` | GET | No | Test DB session |
| `/auth/signup` | POST | No | Create account |
| `/auth/login` | POST | No | Get JWT token |
| `/auth/me` | GET | **YES** | Get current user |

---

## 📖 Full Documentation

- **Testing Guide:** `AUTH_TESTING_GUIDE.md`
- **Implementation Summary:** `AUTH_IMPLEMENTATION_SUMMARY.md`
- **Database Setup:** `SETUP.md`

---

## ✅ What's Implemented

- [x] User signup with email validation
- [x] Secure password hashing (bcrypt)
- [x] JWT-based login
- [x] Protected /auth/me endpoint
- [x] Role support (ACO/CMS)
- [x] Automatic table creation
- [x] Duplicate email prevention
- [x] All existing endpoints preserved

**Ready for React frontend integration!** 🎉
