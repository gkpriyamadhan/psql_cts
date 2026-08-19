# Frontend-Backend Connection Configuration 🔗

## 📍 Where the FastAPI URL is Configured

### ⭐ Main Location (PRIMARY)

**File:** `frontend/src/services/api.js`

**Line 4:**
```javascript
const API_BASE_URL = 'http://127.0.0.1:8000';
```

**Full Path:**
```
C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend\src\services\api.js
```

---

## 📂 Frontend Folder Structure

```
frontend/
├── src/
│   ├── services/
│   │   └── api.js              ⭐ FASTAPI URL IS HERE (Line 4)
│   ├── context/
│   │   └── AuthContext.jsx     (Uses api.js)
│   ├── pages/
│   │   ├── Login.jsx           (Uses api.js)
│   │   ├── Signup.jsx          (Uses api.js)
│   │   └── Home.jsx            (Uses api.js)
│   ├── routes/
│   │   └── ProtectedRoute.jsx  (Uses api.js)
│   ├── App.jsx
│   ├── main.jsx
│   └── index.css
├── vite.config.js
└── package.json
```

---

## 🔍 Detailed View of api.js

```javascript
// File: frontend/src/services/api.js
// Location: C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend\src\services\api.js

import axios from 'axios';

// ⭐⭐⭐ FASTAPI URL CONFIGURED HERE ⭐⭐⭐
const API_BASE_URL = 'http://127.0.0.1:8000';
// ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
// This is the ONLY place where backend URL is defined!

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,  // ← Uses the URL defined above
  headers: {
    'Content-Type': 'application/json',
  },
});

// All API calls use this base URL:
export const authAPI = {
  signup: async (userData) => {
    // POST to: http://127.0.0.1:8000/auth/signup
    const response = await api.post('/auth/signup', userData);
  },
  
  login: async (credentials) => {
    // POST to: http://127.0.0.1:8000/auth/login
    const response = await api.post('/auth/login', credentials);
  },
  
  getMe: async () => {
    // GET from: http://127.0.0.1:8000/auth/me
    const response = await api.get('/auth/me');
  },
};
```

---

## 🌐 How Components Use It

### Example: Login Page

```javascript
// File: frontend/src/pages/Login.jsx

import { authAPI } from '../services/api';  // ← Imports from api.js

const Login = () => {
  const handleSubmit = async (e) => {
    // This calls: http://127.0.0.1:8000/auth/login
    const result = await authAPI.login({
      email: formData.email,
      password: formData.password
    });
  };
};
```

**Flow:**
```
Login.jsx 
  → imports authAPI from '../services/api.js'
    → authAPI.login() 
      → api.post('/auth/login')
        → baseURL: 'http://127.0.0.1:8000'
          → Final URL: http://127.0.0.1:8000/auth/login
```

---

## 🎯 URL Breakdown

### Current Configuration:
```javascript
const API_BASE_URL = 'http://127.0.0.1:8000';
```

### What This Means:

| Component | Value |
|-----------|-------|
| Protocol | `http://` |
| Host | `127.0.0.1` (localhost) |
| Port | `8000` |
| Base Path | (none) |

### All API Endpoints:

When you call `api.post('/auth/signup')`, it becomes:
```
http://127.0.0.1:8000 + /auth/signup 
= http://127.0.0.1:8000/auth/signup
```

| API Call | Endpoint Called |
|----------|----------------|
| `api.post('/auth/signup')` | `http://127.0.0.1:8000/auth/signup` |
| `api.post('/auth/login')` | `http://127.0.0.1:8000/auth/login` |
| `api.get('/auth/me')` | `http://127.0.0.1:8000/auth/me` |

---

## 🔧 How to Change the Backend URL

### For Local Development (Current):
```javascript
// frontend/src/services/api.js
const API_BASE_URL = 'http://127.0.0.1:8000';
```

### For Production Deployment:
```javascript
// frontend/src/services/api.js
const API_BASE_URL = 'https://your-backend.com';
```

### For Different Port:
```javascript
// frontend/src/services/api.js
const API_BASE_URL = 'http://127.0.0.1:5000';  // If backend runs on port 5000
```

### Using Environment Variables (Best Practice):
```javascript
// frontend/src/services/api.js
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';
```

Then create `.env` file:
```bash
# frontend/.env
VITE_API_URL=http://127.0.0.1:8000
```

---

## 📊 Complete Connection Flow

```
┌─────────────────────────────────────────────────────────────┐
│ Frontend Component (e.g., Login.jsx)                        │
│ Location: frontend/src/pages/Login.jsx                      │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ imports authAPI
                         ↓
┌─────────────────────────────────────────────────────────────┐
│ API Service Layer                                           │
│ File: frontend/src/services/api.js                          │
│ Line 4: const API_BASE_URL = 'http://127.0.0.1:8000'       │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ axios.post()
                         ↓
┌─────────────────────────────────────────────────────────────┐
│ HTTP Request                                                │
│ URL: http://127.0.0.1:8000/auth/login                       │
│ Method: POST                                                │
│ Body: { email, password }                                   │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ Network Request
                         ↓
┌─────────────────────────────────────────────────────────────┐
│ FastAPI Backend                                             │
│ Location: backend/app/main.py                               │
│ Endpoint: POST /auth/login                                  │
│ Function: login() in auth_routes.py                         │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔍 Finding the URL (Quick Reference)

### Command Line:
```powershell
# Search for API_BASE_URL in frontend
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend
Select-String -Path "src\**\*.js" -Pattern "API_BASE_URL"
```

**Result:**
```
src\services\api.js:4:const API_BASE_URL = 'http://127.0.0.1:8000';
```

---

## 📝 File Contents at a Glance

### frontend/src/services/api.js (First 20 lines)
```javascript
1  import axios from 'axios';
2  
3  // Backend API base URL
4  const API_BASE_URL = 'http://127.0.0.1:8000';  ← HERE!
5  
6  // Create axios instance with default config
7  const api = axios.create({
8    baseURL: API_BASE_URL,
9    headers: {
10     'Content-Type': 'application/json',
11   },
12 });
13
14 // Add request interceptor to include JWT token
15 api.interceptors.request.use(
16   (config) => {
17     const token = localStorage.getItem('access_token');
18     if (token) {
19       config.headers.Authorization = `Bearer ${token}`;
20     }
```

---

## 🎯 Why Only One Location?

### ✅ Centralized Configuration (Current Approach)

**Advantages:**
- ✅ Change URL in ONE place
- ✅ All components automatically use updated URL
- ✅ Easy to manage
- ✅ Consistent across entire app

```javascript
// api.js - SINGLE SOURCE OF TRUTH
const API_BASE_URL = 'http://127.0.0.1:8000';

// All these use the same base URL:
authAPI.signup()  → http://127.0.0.1:8000/auth/signup
authAPI.login()   → http://127.0.0.1:8000/auth/login
authAPI.getMe()   → http://127.0.0.1:8000/auth/me
```

### ❌ Multiple Locations (Bad Practice)

**Problems:**
- ❌ URL hardcoded in every component
- ❌ Change backend? Update 20 files!
- ❌ Easy to miss one and cause bugs
- ❌ Maintenance nightmare

```javascript
// Login.jsx
axios.post('http://127.0.0.1:8000/auth/login')

// Signup.jsx  
axios.post('http://127.0.0.1:8000/auth/signup')

// Home.jsx
axios.get('http://127.0.0.1:8000/auth/me')

// ❌ URL repeated everywhere!
```

---

## 🚀 Quick Change Guide

### To Change Backend URL:

**Step 1:** Open file
```
C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend\src\services\api.js
```

**Step 2:** Change Line 4
```javascript
// From:
const API_BASE_URL = 'http://127.0.0.1:8000';

// To:
const API_BASE_URL = 'https://your-production-api.com';
```

**Step 3:** Save and restart frontend
```powershell
# Frontend will auto-reload (Vite hot reload)
# All API calls now go to new URL!
```

---

## 📊 Summary

| Question | Answer |
|----------|--------|
| **Where is FastAPI URL?** | `frontend/src/services/api.js` |
| **What line?** | Line 4 |
| **Current value?** | `http://127.0.0.1:8000` |
| **Used by which files?** | All pages (Login, Signup, Home) via imports |
| **How many times defined?** | Only ONCE (best practice) |

---

## 🎯 File Path

### Absolute Path:
```
C:\Users\madha\OneDrive\Desktop\CTS_VBC\frontend\src\services\api.js
```

### Relative Path (from frontend folder):
```
src/services/api.js
```

### Relative Path (from component):
```javascript
// From Login.jsx
import { authAPI } from '../services/api';

// From App.jsx  
import { authAPI } from './services/api';
```

---

**The FastAPI URL is configured in ONLY ONE PLACE:**
**`frontend/src/services/api.js` at Line 4** 🎯
