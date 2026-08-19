# Authentication Testing Guide

This guide shows you how to test the complete authentication system.

## 🚀 Quick Start

### 1. Install Dependencies

```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
pip install -r requirements.txt
```

This installs:
- `passlib[bcrypt]` - Password hashing
- `python-jose[cryptography]` - JWT token handling
- `python-multipart` - Form data support
- `email-validator` - Email validation

### 2. Configure Environment

Make sure your `.env` file has both database and JWT settings:

```env
DATABASE_URL=postgresql+psycopg://postgres:your_password@localhost:5432/vbc_db

SECRET_KEY=your_secret_key_here_change_this_in_production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**For production, generate a secure secret key:**
```powershell
# On Windows with Python
python -c "import secrets; print(secrets.token_hex(32))"
```

### 3. Start the Server

```powershell
uvicorn app.main:app --reload
```

You should see:
```
✅ Database tables created successfully
INFO:     Uvicorn running on http://127.0.0.1:8000
```

The `users` table is automatically created on startup!

---

## 📝 Testing with Swagger UI (Easiest Method)

Open your browser: **http://127.0.0.1:8000/docs**

### Test 1: Create a User Account (Signup)

1. Find **POST /auth/signup**
2. Click "Try it out"
3. Enter this example data:

```json
{
  "name": "John Doe",
  "email": "john.doe@example.com",
  "password": "securepassword123",
  "role": "ACO"
}
```

4. Click "Execute"

**Expected Response (201 Created):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john.doe@example.com",
  "role": "ACO",
  "created_at": "2024-01-15T10:30:00.123456+00:00"
}
```

**✅ Success!** User created with hashed password (never stored in plain text)

**Try another user with CMS role:**
```json
{
  "name": "Jane Smith",
  "email": "jane.smith@cms.gov",
  "password": "anothersecurepass",
  "role": "CMS"
}
```

### Test 2: Login

1. Find **POST /auth/login**
2. Click "Try it out"
3. Enter:

```json
{
  "email": "john.doe@example.com",
  "password": "securepassword123"
}
```

4. Click "Execute"

**Expected Response (200 OK):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJqb2huLmRvZ...",
  "token_type": "bearer",
  "user_id": 1,
  "name": "John Doe",
  "email": "john.doe@example.com",
  "role": "ACO"
}
```

**✅ Copy the `access_token` value** - you'll need it for the next test!

### Test 3: Get Current User Info (Protected Endpoint)

This endpoint requires authentication.

**Step 1: Authorize in Swagger**
1. Click the **"Authorize"** button (🔒 lock icon) at the top right
2. In the popup, enter: `Bearer <your_access_token>`
   - Example: `Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`
3. Click "Authorize"
4. Click "Close"

**Step 2: Test the endpoint**
1. Find **GET /auth/me**
2. Click "Try it out"
3. Click "Execute"

**Expected Response (200 OK):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john.doe@example.com",
  "role": "ACO",
  "created_at": "2024-01-15T10:30:00.123456+00:00"
}
```

**✅ Success!** The token was validated and your user info was returned.

**To test without token:**
1. Click "Authorize" again
2. Click "Logout"
3. Try GET /auth/me again
4. You should get a **401 Unauthorized** error

---

## 🧪 Testing with cURL (Command Line)

### Test Signup
```powershell
curl -X POST "http://127.0.0.1:8000/auth/signup" `
  -H "Content-Type: application/json" `
  -d '{
    "name": "John Doe",
    "email": "john.doe@example.com",
    "password": "securepassword123",
    "role": "ACO"
  }'
```

### Test Login
```powershell
curl -X POST "http://127.0.0.1:8000/auth/login" `
  -H "Content-Type: application/json" `
  -d '{
    "email": "john.doe@example.com",
    "password": "securepassword123"
  }'
```

Save the `access_token` from the response.

### Test /auth/me (with token)
```powershell
curl -X GET "http://127.0.0.1:8000/auth/me" `
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN_HERE"
```

---

## 🧪 Testing with Python requests

```python
import requests

BASE_URL = "http://127.0.0.1:8000"

# 1. Signup
signup_data = {
    "name": "John Doe",
    "email": "john.doe@example.com",
    "password": "securepassword123",
    "role": "ACO"
}
response = requests.post(f"{BASE_URL}/auth/signup", json=signup_data)
print("Signup:", response.json())

# 2. Login
login_data = {
    "email": "john.doe@example.com",
    "password": "securepassword123"
}
response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
login_response = response.json()
print("Login:", login_response)

# Get the token
token = login_response["access_token"]

# 3. Get current user info
headers = {"Authorization": f"Bearer {token}"}
response = requests.get(f"{BASE_URL}/auth/me", headers=headers)
print("Current User:", response.json())
```

---

## ✅ Validation Tests

### Test: Duplicate Email Prevention
1. Signup with an email (e.g., `john.doe@example.com`)
2. Try to signup again with the **same email**
3. **Expected:** 400 Bad Request - "Email already registered"

### Test: Invalid Role
1. Try signup with `"role": "INVALID"`
2. **Expected:** 400 Bad Request - "Invalid role. Must be either 'ACO' or 'CMS'"

### Test: Invalid Email Format
1. Try signup with `"email": "notanemail"`
2. **Expected:** 422 Unprocessable Entity - Validation error

### Test: Weak Password
1. Try signup with `"password": "123"` (too short)
2. **Expected:** 422 Unprocessable Entity - Validation error (min 8 characters)

### Test: Wrong Password
1. Login with correct email but wrong password
2. **Expected:** 401 Unauthorized - "Incorrect email or password"

### Test: Non-existent User
1. Login with an email that doesn't exist
2. **Expected:** 401 Unauthorized - "Incorrect email or password"

### Test: Invalid Token
1. Try GET /auth/me with a fake token
2. **Expected:** 401 Unauthorized - "Could not validate credentials"

### Test: Expired Token
1. Set `ACCESS_TOKEN_EXPIRE_MINUTES=0.1` in .env (6 seconds)
2. Login and get a token
3. Wait 10 seconds
4. Try GET /auth/me
5. **Expected:** 401 Unauthorized

---

## 🔍 Verifying in Database

Connect to PostgreSQL and check the users table:

```sql
-- View all users
SELECT id, name, email, role, created_at FROM users;

-- Check password is hashed (not plain text)
SELECT email, password_hash FROM users;
```

The `password_hash` should look like:
```
$2b$12$abcdefghijklmnopqrstuvwxyz1234567890...
```

This is bcrypt hashing - the password is **never** stored in plain text!

---

## 📊 All Available Endpoints

| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| GET | `/` | No | API root |
| GET | `/health` | No | Health check |
| GET | `/db-test` | No | Test database connection |
| GET | `/db-session-test` | No | Test database session |
| POST | `/auth/signup` | No | Create new user account |
| POST | `/auth/login` | No | Login and get JWT token |
| GET | `/auth/me` | **Yes** | Get current user info |

---

## 🐛 Troubleshooting

### Error: "DATABASE_URL environment variable is not set"
- Check `.env` file exists in `backend` directory
- Verify `DATABASE_URL` is configured

### Error: "SECRET_KEY environment variable is not set"
- Add `SECRET_KEY` to `.env` file
- Use a random string for development: `SECRET_KEY=dev_secret_key_12345`

### Error: Database table doesn't exist
- The `users` table is created automatically on startup
- Check console for "✅ Database tables created successfully"
- If not, restart: `uvicorn app.main:app --reload`

### Error: "Could not validate credentials" on /auth/me
- Make sure you included "Bearer " before the token
- Check token hasn't expired (default: 30 minutes)
- Verify you're using the token from the login response

### Error: Import errors
- Run: `pip install -r requirements.txt` again
- Make sure you're in the `backend` directory

---

## 🔐 Security Features Implemented

✅ **Password Hashing**: bcrypt algorithm (industry standard)  
✅ **JWT Tokens**: Secure token-based authentication  
✅ **Token Expiration**: Tokens expire after 30 minutes (configurable)  
✅ **Email Validation**: Using email-validator library  
✅ **Duplicate Prevention**: Cannot register same email twice  
✅ **Environment Variables**: No secrets hardcoded in code  
✅ **Password Requirements**: Minimum 8 characters  
✅ **Protected Endpoints**: /auth/me requires valid token  

---

## 🎯 Next Steps for Your Frontend

When building your React frontend, you'll need to:

1. **Signup Flow:**
   - POST to `/auth/signup` with name, email, password, role
   - Show success message or validation errors

2. **Login Flow:**
   - POST to `/auth/login` with email, password
   - Store `access_token` in localStorage or secure cookie
   - Store user info (user_id, name, email, role)

3. **Protected Requests:**
   - Include header: `Authorization: Bearer ${token}`
   - If 401 response, redirect to login

4. **Example React/Axios:**
```javascript
// Login
const response = await axios.post('http://127.0.0.1:8000/auth/login', {
  email: 'john.doe@example.com',
  password: 'securepassword123'
});
const { access_token, user_id, name, email, role } = response.data;
localStorage.setItem('token', access_token);

// Protected request
const token = localStorage.getItem('token');
const response = await axios.get('http://127.0.0.1:8000/auth/me', {
  headers: { 'Authorization': `Bearer ${token}` }
});
```

---

## ✨ Summary

Your authentication system is now fully functional with:
- ✅ User signup with email validation
- ✅ Secure password hashing (bcrypt)
- ✅ JWT-based login
- ✅ Protected endpoints
- ✅ Role-based access (ACO/CMS)
- ✅ Automatic table creation
- ✅ All existing endpoints preserved

**Happy testing!** 🎉
