# React Frontend Setup Guide

## Quick Start

### Step 1: Install Dependencies

Open PowerShell in the frontend directory and run:

```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend
npm install
```

This will install:
- react & react-dom (18.2.0)
- react-router-dom (6.22.0)
- axios (1.6.7)
- vite (5.1.4)
- @vitejs/plugin-react (4.2.1)

### Step 2: Verify Backend is Running

The backend must be running before starting the frontend.

```powershell
# In a separate PowerShell window
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Verify backend at: http://127.0.0.1:8000/health

### Step 3: Start Frontend

```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend
npm run dev
```

Frontend will be available at: **http://localhost:5173**

---

## Complete Testing Flow

### Test 1: Sign Up

1. Open: http://localhost:5173
2. You'll see the login page
3. Click "Sign Up" link
4. Fill in the signup form:
   - **Name:** John Smith
   - **Email:** john.smith@example.com
   - **Password:** TestPass123!
   - **Confirm Password:** TestPass123!
   - **Role:** ACO
5. Click "Sign Up"
6. ✅ You should see: "Account created successfully! Redirecting to login..."
7. ✅ Automatically redirected to login page

### Test 2: Login

1. On the login page, enter:
   - **Email:** john.smith@example.com
   - **Password:** TestPass123!
2. Click "Login"
3. ✅ You should be redirected to /home
4. ✅ JWT token is stored in localStorage
5. ✅ Backend GET /auth/me is called automatically

### Test 3: Home Page

On the home page, you should see:
- ✅ "Welcome, John Smith"
- ✅ "Role: ACO"
- ✅ "Email: john.smith@example.com"
- ✅ "User ID: <your_id>"
- ✅ "Member Since: <date>"
- ✅ Logout button in navigation

### Test 4: Logout

1. Click "Logout" button
2. ✅ JWT token removed from localStorage
3. ✅ Redirected to login page
4. ✅ Cannot access /home anymore

### Test 5: Protected Route

1. After logging out, try to manually visit: http://localhost:5173/home
2. ✅ Should automatically redirect to /login

---

## How It Works

### Frontend → Backend Connection

**1. Sign Up Flow:**
```
User fills form
   ↓
POST http://127.0.0.1:8000/auth/signup
Body: { name, email, password, role }
   ↓
Backend creates user
   ↓
Returns: { id, name, email, role, created_at }
   ↓
Frontend shows success message
   ↓
Redirect to /login
```

**2. Login Flow:**
```
User enters email/password
   ↓
POST http://127.0.0.1:8000/auth/login
Body: { email, password }
   ↓
Backend validates credentials
   ↓
Returns: { access_token, token_type, user_id, name, email, role }
   ↓
Frontend stores JWT in localStorage
   ↓
GET http://127.0.0.1:8000/auth/me
Headers: Authorization: Bearer <token>
   ↓
Returns: { id, name, email, role, created_at }
   ↓
Frontend stores user data
   ↓
Redirect to /home
```

**3. Protected Route Flow:**
```
User tries to access /home
   ↓
ProtectedRoute component checks localStorage for token
   ↓
If no token: Redirect to /login
   ↓
If token exists: Render /home
   ↓
Home page loads user from AuthContext
   ↓
Display user information
```

**4. Logout Flow:**
```
User clicks Logout button
   ↓
Remove 'access_token' from localStorage
Remove 'user' from localStorage
   ↓
Clear AuthContext user state
   ↓
Redirect to /login
```

---

## JWT Token Details

### Storage
- **Location:** `localStorage`
- **Key:** `access_token`
- **Value:** JWT string (e.g., `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...`)

### Usage
Every protected API request includes:
```
Authorization: Bearer <access_token>
```

This is handled automatically by the axios interceptor in `src/services/api.js`.

### Expiration
- **Default:** 30 minutes (configured in backend)
- **What happens when expired:**
  1. Backend returns 401 Unauthorized
  2. Axios interceptor catches the error
  3. Token is removed from localStorage
  4. User is redirected to /login

---

## File Explanations

### Created Files

| File | Purpose |
|------|---------|
| `src/services/api.js` | Backend API configuration and authentication functions |
| `src/context/AuthContext.jsx` | React Context for global authentication state |
| `src/routes/ProtectedRoute.jsx` | HOC to protect routes requiring authentication |
| `src/pages/Login.jsx` | Login page component |
| `src/pages/Signup.jsx` | Signup page component |
| `src/pages/Home.jsx` | Protected home/dashboard page |
| `src/App.jsx` | Main app with routing configuration |
| `src/main.jsx` | React entry point |
| `src/index.css` | Global styles (healthcare analytics theme) |
| `vite.config.js` | Vite build configuration |
| `package.json` | Dependencies and npm scripts |
| `index.html` | HTML template |

### Key Components

**src/services/api.js**
- Axios instance configured for backend
- Request interceptor adds JWT to headers
- Response interceptor handles 401 errors
- Auth functions: signup, login, getMe, logout

**src/context/AuthContext.jsx**
- Global authentication state
- `user` - Current user object
- `loading` - Loading state
- `login()` - Login function
- `signup()` - Signup function
- `logout()` - Logout function
- `isAuthenticated` - Boolean auth status

**src/routes/ProtectedRoute.jsx**
- Checks if user is authenticated
- Redirects to /login if not authenticated
- Shows loading spinner while checking

---

## Backend Endpoints Used

| Endpoint | Method | Auth | Request | Response |
|----------|--------|------|---------|----------|
| `/auth/signup` | POST | No | `{name, email, password, role}` | `{id, name, email, role, created_at}` |
| `/auth/login` | POST | No | `{email, password}` | `{access_token, token_type, user_id, name, email, role}` |
| `/auth/me` | GET | **Yes** | Headers: `Authorization: Bearer <token>` | `{id, name, email, role, created_at}` |

---

## Troubleshooting

### "Cannot connect to backend"

**Check:**
1. Is backend running? Visit: http://127.0.0.1:8000/health
2. Is port 8000 available?
3. Check backend console for errors

**Fix:**
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

### "CORS policy error"

**Error message in console:**
```
Access to XMLHttpRequest blocked by CORS policy
```

**Fix:** Backend already has CORS configured. Verify in `backend/app/main.py`:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    ...
)
```

If CORS_ORIGINS in `.env` doesn't include `http://localhost:5173`, add it:
```
CORS_ORIGINS=http://localhost:3000,http://localhost:5173
```

Then restart backend.

### "Login fails with 500 error"

**Check backend logs for:**
- bcrypt errors (must be version 4.2.1)
- Database connection errors
- Password hashing errors

**Fix:**
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\venv\Scripts\python.exe -m pip install bcrypt==4.2.1
```

### "Cannot access /home after login"

**Check:**
1. Open browser DevTools (F12)
2. Go to Application → Local Storage
3. Verify `access_token` is present
4. Go to Console tab - check for errors
5. Go to Network tab - check if GET /auth/me succeeded

### "npm install fails"

**Error:** `npm: command not found` or similar

**Fix:** Install Node.js from https://nodejs.org/

**Verify installation:**
```powershell
node --version
npm --version
```

---

## Development Tips

### Check localStorage

```javascript
// In browser console (F12)
console.log(localStorage.getItem('access_token'));
console.log(localStorage.getItem('user'));
```

### Clear localStorage

```javascript
// In browser console
localStorage.clear();
```

### Test API directly

```powershell
# Test backend signup
Invoke-RestMethod -Uri "http://127.0.0.1:8000/auth/signup" -Method POST -Body '{"name":"Test","email":"test@test.com","password":"Test123!","role":"ACO"}' -ContentType "application/json"

# Test backend login
Invoke-RestMethod -Uri "http://127.0.0.1:8000/auth/login" -Method POST -Body '{"email":"test@test.com","password":"Test123!"}' -ContentType "application/json"

# Test /auth/me (replace TOKEN)
Invoke-RestMethod -Uri "http://127.0.0.1:8000/auth/me" -Headers @{Authorization="Bearer TOKEN"}
```

---

## Next Steps

After verifying the authentication demo works:

1. ✅ **Authentication is complete**
2. 🔜 **Build VBC analytics dashboard:**
   - Contract performance metrics
   - Healthcare provider analytics
   - ACO/CMS specific views
   - Data visualization charts
   - Real-time dashboards

3. 🔜 **Add features:**
   - User profile management
   - Password reset
   - Remember me
   - Role-based access control

---

## Summary

✅ **What's Working:**
- Sign Up page with validation
- Login page with JWT authentication
- Protected /home route
- JWT storage and management
- Automatic token validation
- Logout functionality
- Error handling
- Professional healthcare UI

✅ **Backend Integration:**
- POST /auth/signup - Create user
- POST /auth/login - Get JWT token
- GET /auth/me - Get current user (protected)

✅ **Security:**
- JWT tokens in Authorization header
- Protected routes redirect to login
- Expired tokens automatically handled
- Passwords validated (min 8 characters)

**The authentication demo is complete and ready to test!** 🎉
