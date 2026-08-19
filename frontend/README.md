# VBC Command Center - Frontend

React frontend for the Value-Based Care Contract Performance Analytics platform.

## Tech Stack

- **React 18** - UI library
- **Vite** - Build tool
- **React Router DOM** - Client-side routing
- **Axios** - HTTP client
- **CSS** - Styling

## Project Structure

```
frontend/
├── public/               # Static assets
├── src/
│   ├── components/       # Reusable components
│   ├── context/          # React Context providers
│   │   └── AuthContext.jsx
│   ├── pages/            # Page components
│   │   ├── Login.jsx
│   │   ├── Signup.jsx
│   │   └── Home.jsx
│   ├── routes/           # Route protection
│   │   └── ProtectedRoute.jsx
│   ├── services/         # API service layer
│   │   └── api.js
│   ├── App.jsx          # Main app component
│   ├── main.jsx         # Entry point
│   └── index.css        # Global styles
├── index.html           # HTML template
├── vite.config.js       # Vite configuration
└── package.json         # Dependencies
```

## Backend Integration

### API Endpoints Used

The frontend connects to the FastAPI backend at `http://127.0.0.1:8000`:

- **POST /auth/signup** - Create new user account
  - Request: `{ name, email, password, role }`
  - Response: `{ id, name, email, role, created_at }`

- **POST /auth/login** - Authenticate user
  - Request: `{ email, password }`
  - Response: `{ access_token, token_type, user_id, name, email, role }`

- **GET /auth/me** - Get current user (protected)
  - Headers: `Authorization: Bearer <JWT_TOKEN>`
  - Response: `{ id, name, email, role, created_at }`

### Authentication Flow

1. **Signup:** User fills signup form → POST /auth/signup → Redirect to login
2. **Login:** User enters credentials → POST /auth/login → Receive JWT token → Store in localStorage → Fetch user data (GET /auth/me) → Redirect to /home
3. **Protected Routes:** Check JWT in localStorage → Validate with GET /auth/me → Grant/deny access
4. **Logout:** Remove JWT from localStorage → Redirect to login

### JWT Storage

- **Storage Location:** `localStorage`
- **Key:** `access_token`
- **Format:** JWT string
- **Sent As:** `Authorization: Bearer <token>` header

### User Data Storage

- **Storage Location:** `localStorage`
- **Key:** `user`
- **Format:** JSON string of `{ user_id, name, email, role }`

## Setup Instructions

### Prerequisites

- Node.js 16+ and npm
- Backend running at `http://127.0.0.1:8000`

### Installation

```bash
# Navigate to frontend directory
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will be available at: **http://localhost:5173**

### Build for Production

```bash
npm run build
```

Output will be in the `dist/` directory.

## Testing the Complete Flow

### 1. Start Backend

```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

Backend should be running at `http://127.0.0.1:8000`

### 2. Start Frontend

```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend
npm run dev
```

Frontend should be running at `http://localhost:5173`

### 3. Test Signup → Login → Home → Logout

**Step 1: Signup**
1. Open `http://localhost:5173`
2. Click "Sign Up" link
3. Fill in the form:
   - Name: Your Name
   - Email: your@example.com
   - Password: SecurePass123!
   - Confirm Password: SecurePass123!
   - Role: ACO or CMS
4. Click "Sign Up"
5. ✅ Success message appears
6. ✅ Automatically redirected to login

**Step 2: Login**
1. Enter your email and password
2. Click "Login"
3. ✅ JWT token stored in localStorage
4. ✅ GET /auth/me called to fetch user data
5. ✅ Redirected to /home

**Step 3: Home Page**
1. ✅ See "Welcome, Your Name"
2. ✅ See your role (ACO or CMS)
3. ✅ See your email
4. ✅ See placeholder dashboard message

**Step 4: Logout**
1. Click "Logout" button
2. ✅ JWT removed from localStorage
3. ✅ Redirected to /login
4. ✅ Cannot access /home without logging in again

### 4. Test Protected Routes

**Try accessing /home without login:**
1. Clear localStorage or logout
2. Manually navigate to `http://localhost:5173/home`
3. ✅ Should redirect to `/login`

**Try with invalid token:**
1. Set invalid token in localStorage
2. Try to access /home
3. ✅ Backend returns 401
4. ✅ Token cleared, redirected to login

## Error Handling

The frontend handles these errors:

- **Invalid credentials** - Shows "Invalid email or password"
- **Email already registered** - Shows "Email already registered"
- **Password mismatch** - Shows "Passwords do not match"
- **Weak password** - Shows "Password must be at least 8 characters"
- **Network error** - Shows "Failed to connect to server"
- **Invalid/expired token** - Automatically logs out and redirects to login
- **Backend unavailable** - Shows appropriate error message

## CORS Configuration

If you see CORS errors in the browser console:

```
Access to XMLHttpRequest at 'http://127.0.0.1:8000/auth/login' from origin 'http://localhost:5173' has been blocked by CORS policy
```

**Solution:** The backend needs to add CORS middleware.

**Required Backend Change (FastAPI):**

In `backend/app/main.py`, add:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

**Note:** The backend in this project already has CORS configured via environment variable `CORS_ORIGINS`.

## Features

### Implemented

- ✅ Sign Up page with validation
- ✅ Login page with JWT authentication
- ✅ Protected routes (/home requires authentication)
- ✅ JWT token storage in localStorage
- ✅ Automatic token validation on protected routes
- ✅ User context management (React Context)
- ✅ Logout functionality
- ✅ Error handling and user feedback
- ✅ Loading states
- ✅ Responsive design
- ✅ Professional healthcare analytics UI

### Not Implemented (Future)

- ❌ VBC analytics dashboard (placeholder only)
- ❌ Contract performance metrics
- ❌ Data visualization charts
- ❌ User profile management
- ❌ Password reset
- ❌ Remember me functionality

## Development Notes

- **Backend URL:** Configured in `src/services/api.js` as `http://127.0.0.1:8000`
- **Vite Proxy:** Configured in `vite.config.js` but not used (direct backend calls)
- **Token Expiration:** Backend default is 30 minutes
- **Auto Logout:** If token expires, user is automatically logged out on next API call

## Troubleshooting

### Backend not responding
- Ensure FastAPI is running: `uvicorn app.main:app --reload`
- Check backend at: `http://127.0.0.1:8000/health`

### CORS errors
- Verify backend has CORS middleware configured
- Check `CORS_ORIGINS` in backend `.env` includes `http://localhost:5173`

### Login fails with 500 error
- Check backend logs
- Verify database connection
- Ensure bcrypt version is 4.2.1 (not 5.0+)

### Cannot access /home after login
- Open browser DevTools → Application → Local Storage
- Verify `access_token` is stored
- Check Console for any errors

## Support

For issues, check:
- Browser console (F12) for frontend errors
- Backend logs for API errors
- Network tab in DevTools for request/response details

---

**This is a demo authentication frontend. The actual VBC analytics dashboard will be built in the next phase.**
