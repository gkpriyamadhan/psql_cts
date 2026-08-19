# VBC Command Center - Complete Flow Analysis 🔍

## ✅ YES - Everything is Fully Integrated!

**Frontend (React)** ↔️ **Backend (FastAPI)** ↔️ **Database (PostgreSQL in pgAdmin)**

---

## 🎯 Architecture Overview

```
┌─────────────────────┐
│   User Browser      │
│  localhost:5173     │
└──────────┬──────────┘
           │
           │ HTTP Requests (axios)
           │ POST /auth/signup
           │ POST /auth/login
           │ GET /auth/me
           ↓
┌─────────────────────────────────────┐
│   React Frontend (Vite)             │
│   • React Router (routing)          │
│   • AuthContext (state)             │
│   • api.js (axios + JWT)            │
│   • Login/Signup/Home pages         │
└──────────┬──────────────────────────┘
           │
           │ JWT Bearer Token
           │ Authorization: Bearer <token>
           ↓
┌─────────────────────────────────────┐
│   FastAPI Backend                   │
│   127.0.0.1:8000                    │
│   • CORS enabled                    │
│   • JWT authentication              │
│   • Password hashing (bcrypt)       │
│   • SQLAlchemy ORM                  │
└──────────┬──────────────────────────┘
           │
           │ SQL Queries (SQLAlchemy)
           │ psycopg 3 driver
           ↓
┌─────────────────────────────────────┐
│   PostgreSQL Database (pgAdmin)     │
│   localhost:5432                    │
│   Database: cts_vbc                 │
│   Table: users                      │
│   • 4 users currently registered    │
└─────────────────────────────────────┘
```

---

## 🔐 Complete Authentication Flow

### 1️⃣ SIGN UP FLOW

```
User fills signup form in browser
        ↓
┌───────────────────────────────────────────────┐
│ FRONTEND (React)                              │
│ File: src/pages/Signup.jsx                    │
└───────────────────────────────────────────────┘
        ↓
User enters:
  - Name: "Madhan"
  - Email: "madhan@example.com"
  - Password: "SecurePass123!"
  - Role: "ACO"
        ↓
Validates form (passwords match, all fields filled)
        ↓
┌───────────────────────────────────────────────┐
│ FRONTEND API LAYER                            │
│ File: src/services/api.js                     │
│ Function: authAPI.signup()                    │
└───────────────────────────────────────────────┘
        ↓
Makes HTTP POST request:
  URL: http://127.0.0.1:8000/auth/signup
  Body: {
    "name": "Madhan",
    "email": "madhan@example.com",
    "password": "SecurePass123!",
    "role": "ACO"
  }
        ↓
┌───────────────────────────────────────────────┐
│ BACKEND (FastAPI)                             │
│ File: app/routes/auth_routes.py               │
│ Endpoint: POST /auth/signup                   │
└───────────────────────────────────────────────┘
        ↓
1. Validates input (Pydantic schema)
2. Checks if email already exists in database
        ↓
┌───────────────────────────────────────────────┐
│ DATABASE QUERY #1                             │
│ SELECT * FROM users WHERE email = ?           │
└───────────────────────────────────────────────┘
        ↓
If email exists → Return 409 Conflict
If email new → Continue
        ↓
3. Hash password using bcrypt
   Plain: "SecurePass123!"
   Hash: "$2b$12$..."
        ↓
4. Create new user record
        ↓
┌───────────────────────────────────────────────┐
│ DATABASE QUERY #2                             │
│ INSERT INTO users (name, email,               │
│   password_hash, role, created_at)            │
│ VALUES (?, ?, ?, ?, NOW())                    │
└───────────────────────────────────────────────┘
        ↓
5. PostgreSQL saves to database
   New row in 'users' table in pgAdmin
        ↓
6. Backend returns user data (without password):
   {
     "id": 5,
     "name": "Madhan",
     "email": "madhan@example.com",
     "role": "ACO",
     "created_at": "2026-08-19T14:30:00+05:30"
   }
        ↓
Frontend receives response
        ↓
Redirects to /login page
```

### 2️⃣ LOGIN FLOW

```
User enters credentials in login form
        ↓
┌───────────────────────────────────────────────┐
│ FRONTEND (React)                              │
│ File: src/pages/Login.jsx                     │
└───────────────────────────────────────────────┘
        ↓
User enters:
  - Email: "madhan@example.com"
  - Password: "SecurePass123!"
        ↓
┌───────────────────────────────────────────────┐
│ FRONTEND API LAYER                            │
│ File: src/services/api.js                     │
│ Function: authAPI.login()                     │
└───────────────────────────────────────────────┘
        ↓
Makes HTTP POST request:
  URL: http://127.0.0.1:8000/auth/login
  Body: {
    "email": "madhan@example.com",
    "password": "SecurePass123!"
  }
        ↓
┌───────────────────────────────────────────────┐
│ BACKEND (FastAPI)                             │
│ File: app/routes/auth_routes.py               │
│ Endpoint: POST /auth/login                    │
└───────────────────────────────────────────────┘
        ↓
1. Query database for user by email
        ↓
┌───────────────────────────────────────────────┐
│ DATABASE QUERY #1                             │
│ SELECT * FROM users WHERE email = ?           │
└───────────────────────────────────────────────┘
        ↓
PostgreSQL returns user record:
  id: 5
  name: "Madhan"
  email: "madhan@example.com"
  password_hash: "$2b$12$..."
  role: "ACO"
        ↓
2. Verify password using bcrypt
   File: app/auth.py
   Function: verify_password()
        ↓
   Compare:
     Plain: "SecurePass123!"
     Hash: "$2b$12$..." (from database)
        ↓
   ✅ Match = Continue
   ❌ No Match = Return 401 "Incorrect email or password"
        ↓
3. Generate JWT token
   File: app/auth.py
   Function: create_access_token()
        ↓
   Payload: {
     "sub": "madhan@example.com",
     "exp": 1724067600  # 30 minutes from now
   }
   Secret: from .env SECRET_KEY
   Algorithm: HS256
        ↓
   JWT Token: "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
        ↓
4. Backend returns:
   {
     "access_token": "eyJhbGci...",
     "token_type": "bearer",
     "user_id": 5,
     "name": "Madhan",
     "email": "madhan@example.com",
     "role": "ACO"
   }
        ↓
┌───────────────────────────────────────────────┐
│ FRONTEND RECEIVES TOKEN                       │
│ File: src/services/api.js                     │
└───────────────────────────────────────────────┘
        ↓
5. Store in browser localStorage:
   - Key: 'access_token'
     Value: "eyJhbGci..."
   
   - Key: 'user'
     Value: {"user_id": 5, "name": "Madhan", ...}
        ↓
6. Make second request to get full user profile
        ↓
┌───────────────────────────────────────────────┐
│ FRONTEND API LAYER                            │
│ File: src/services/api.js                     │
│ Function: authAPI.getMe()                     │
└───────────────────────────────────────────────┘
        ↓
Makes HTTP GET request:
  URL: http://127.0.0.1:8000/auth/me
  Headers: {
    "Authorization": "Bearer eyJhbGci..."
  }
        ↓
┌───────────────────────────────────────────────┐
│ BACKEND (FastAPI)                             │
│ File: app/routes/auth_routes.py               │
│ Endpoint: GET /auth/me                        │
│ Protected with: Depends(get_current_user)     │
└───────────────────────────────────────────────┘
        ↓
1. Extract JWT token from Authorization header
2. Decode and verify JWT
   File: app/auth.py
   Function: get_current_user()
        ↓
   Validates:
     - Token signature (using SECRET_KEY)
     - Token expiration (30 min)
     - Token payload
        ↓
3. Extract email from token payload
   Email: "madhan@example.com"
        ↓
┌───────────────────────────────────────────────┐
│ DATABASE QUERY #2                             │
│ SELECT * FROM users WHERE email = ?           │
└───────────────────────────────────────────────┘
        ↓
PostgreSQL returns current user data
        ↓
4. Backend returns user profile:
   {
     "id": 5,
     "name": "Madhan",
     "email": "madhan@example.com",
     "role": "ACO",
     "created_at": "2026-08-19T14:30:00+05:30"
   }
        ↓
Frontend receives user data
        ↓
Updates AuthContext state
        ↓
Redirects to /home page
```

### 3️⃣ HOME PAGE (PROTECTED)

```
User navigates to /home
        ↓
┌───────────────────────────────────────────────┐
│ FRONTEND ROUTER                               │
│ File: src/routes/ProtectedRoute.jsx           │
└───────────────────────────────────────────────┘
        ↓
1. Checks if JWT token exists in localStorage
        ↓
   Token exists? → Continue
   No token? → Redirect to /login
        ↓
2. Verifies token with backend (GET /auth/me)
        ↓
   Valid token (200)? → Show Home Page
   Invalid token (401)? → Clear storage, redirect to /login
        ↓
┌───────────────────────────────────────────────┐
│ HOME PAGE                                     │
│ File: src/pages/Home.jsx                      │
└───────────────────────────────────────────────┘
        ↓
Displays:
  - "Welcome, Madhan"
  - "Email: madhan@example.com"
  - "Role: ACO"
  - Logout button
```

### 4️⃣ LOGOUT FLOW

```
User clicks "Logout" button
        ↓
┌───────────────────────────────────────────────┐
│ FRONTEND                                      │
│ File: src/context/AuthContext.jsx             │
│ Function: logout()                            │
└───────────────────────────────────────────────┘
        ↓
1. Remove 'access_token' from localStorage
2. Remove 'user' from localStorage
3. Clear AuthContext state
4. Redirect to /login
        ↓
User is logged out
(No backend call - JWT is stateless)
```

---

## 📊 Database Integration Details

### PostgreSQL Connection

**Database Configuration:**
```
Host: localhost
Port: 5432
Database: cts_vbc
Username: postgres
Password: [from .env file]
```

**Connection String (in backend/.env):**
```
DATABASE_URL=postgresql+psycopg://postgres:2006@localhost:5432/cts_vbc
```

**Driver:** psycopg 3.2.13 (psycopg[binary])

### Current Database State

**Verified via pgAdmin:**
```sql
-- Database: cts_vbc
-- Table: users

CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR NOT NULL,
    email VARCHAR UNIQUE NOT NULL,
    password_hash VARCHAR NOT NULL,
    role VARCHAR(3) NOT NULL,  -- 'ACO' or 'CMS'
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Current Data (4 users):
-- id | name           | email                        | role
-- ---|----------------|------------------------------|-----
-- 1  | Working Now    | workingnow@example.com       | ACO
-- 2  | John Doe       | john.doe@example.com         | ACO
-- 3  | Test User      | testuser@example.com         | ACO
-- 4  | Madhan         | john.smith@aco.health        | ACO
```

**Table Schema in PostgreSQL:**
- ✅ `id` - Auto-incrementing primary key
- ✅ `name` - User's full name (NOT NULL)
- ✅ `email` - Unique email (UNIQUE constraint, indexed)
- ✅ `password_hash` - bcrypt hashed password (NOT NULL)
- ✅ `role` - ENUM (ACO or CMS)
- ✅ `created_at` - Timestamp with timezone

### How Backend Connects to PostgreSQL

**File:** `backend/app/database.py`

```python
# Load DATABASE_URL from .env
DATABASE_URL = os.getenv("DATABASE_URL")
# postgresql+psycopg://postgres:2006@localhost:5432/cts_vbc

# Create SQLAlchemy engine with psycopg driver
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,     # Verify connections
    pool_size=5,            # Connection pool
    max_overflow=10,        # Max extra connections
    pool_recycle=3600       # Recycle after 1 hour
)

# Create session factory
SessionLocal = sessionmaker(bind=engine)

# Dependency injection for routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

**When FastAPI Starts:**
```python
# File: app/main.py
@app.on_event("startup")
def on_startup():
    # Creates 'users' table if it doesn't exist
    Base.metadata.create_all(bind=engine)
```

### Database Operations

**1. User Signup (INSERT)**
```python
# File: app/routes/auth_routes.py
new_user = User(
    name="Madhan",
    email="madhan@example.com",
    password_hash="$2b$12$...",
    role=UserRole.ACO
)
db.add(new_user)
db.commit()
db.refresh(new_user)  # Get auto-generated ID
```

**Generated SQL:**
```sql
INSERT INTO users (name, email, password_hash, role, created_at)
VALUES ('Madhan', 'madhan@example.com', '$2b$12$...', 'ACO', NOW())
RETURNING id, name, email, password_hash, role, created_at;
```

**2. User Login (SELECT)**
```python
# File: app/auth.py
user = db.query(User).filter(User.email == email).first()
```

**Generated SQL:**
```sql
SELECT id, name, email, password_hash, role, created_at
FROM users
WHERE email = 'madhan@example.com'
LIMIT 1;
```

**3. Get Current User (SELECT with JOIN)**
```python
# File: app/auth.py
user = db.query(User).filter(User.email == token_data.email).first()
```

**Generated SQL:**
```sql
SELECT id, name, email, password_hash, role, created_at
FROM users
WHERE email = 'madhan@example.com'
LIMIT 1;
```

---

## 🔄 Data Flow Summary

### Request Path (Frontend → Backend → Database)

```
Browser localStorage
       ↕
React Component
       ↕
AuthContext (React Context API)
       ↕
api.js (Axios with interceptors)
       ↕
HTTP Request (JSON)
       ↕
FastAPI Route Handler
       ↕
Pydantic Schema Validation
       ↕
Authentication Logic (JWT/bcrypt)
       ↕
SQLAlchemy ORM
       ↕
psycopg Driver
       ↕
PostgreSQL Database (pgAdmin)
```

### Response Path (Database → Backend → Frontend)

```
PostgreSQL Database (pgAdmin)
       ↕
psycopg Driver
       ↕
SQLAlchemy ORM
       ↕
Pydantic Model Serialization
       ↕
FastAPI Response
       ↕
HTTP Response (JSON)
       ↕
Axios Response Interceptor
       ↕
React State Update (AuthContext)
       ↕
Component Re-render
       ↕
Browser Display
```

---

## 🔐 Security Flow

### Password Security
1. **User enters:** `SecurePass123!`
2. **Frontend sends:** `SecurePass123!` (plain text over HTTPS in production)
3. **Backend receives:** `SecurePass123!`
4. **Backend hashes:** `$2b$12$tHitd.ZWKUW40ZcQLOPQQecnzb2AmfQIpb8fpXz5mRkfikppAAGD6`
5. **Database stores:** Hash only (never plain text)
6. **Login verification:** Compare hash, never retrieve plain password

### JWT Token Security
1. **Backend creates token:** Uses SECRET_KEY from .env
2. **Token contains:** `{"sub": "email", "exp": timestamp}`
3. **Token is signed:** Can't be modified without SECRET_KEY
4. **Frontend stores:** localStorage (automatically sent with requests)
5. **Backend verifies:** Signature + expiration on every protected request

### CORS Security
```python
# File: app/main.py
allowed_origins = [
    "http://localhost:5173",      # Vite dev server
    "http://localhost:3000",      # Alternative React port
    "http://127.0.0.1:5173",
    "http://127.0.0.1:3000"
]
```

Only these origins can make requests to the backend.

---

## ✅ Integration Verification Checklist

| Component | Status | Evidence |
|-----------|--------|----------|
| **Frontend → Backend** | ✅ Working | API calls succeed, CORS configured |
| **Backend → Database** | ✅ Working | Users saved, queries execute |
| **JWT Authentication** | ✅ Working | Login returns token, protected routes work |
| **Password Hashing** | ✅ Working | Bcrypt hashes in database |
| **Database Tables** | ✅ Created | `users` table exists with 4 records |
| **PostgreSQL Connection** | ✅ Active | psycopg 3 driver connected to cts_vbc |
| **pgAdmin Access** | ✅ Available | Can view database in pgAdmin |
| **Error Handling** | ✅ Working | Wrong password shows clear error |
| **Protected Routes** | ✅ Working | /home requires authentication |
| **Logout** | ✅ Working | Clears token and redirects |

---

## 🎯 Summary

**YES, everything is fully integrated:**

1. ✅ **React Frontend** is built and running on port 5173
2. ✅ **FastAPI Backend** is running on port 8000
3. ✅ **PostgreSQL Database** (cts_vbc) is running on port 5432
4. ✅ **pgAdmin** can access and view the database
5. ✅ **Frontend communicates with Backend** via HTTP REST API
6. ✅ **Backend communicates with PostgreSQL** via SQLAlchemy + psycopg
7. ✅ **4 users already registered** and stored in PostgreSQL
8. ✅ **Complete authentication flow** working end-to-end
9. ✅ **JWT tokens** generated and validated correctly
10. ✅ **Passwords** hashed with bcrypt and verified securely

**You can verify in pgAdmin:**
- Open pgAdmin
- Connect to localhost:5432
- Navigate to: Servers → PostgreSQL → Databases → cts_vbc → Schemas → public → Tables → users
- Right-click → View/Edit Data → All Rows
- You'll see 4 users with hashed passwords

**The complete stack is:**
```
React (Vite) ↔ FastAPI ↔ SQLAlchemy ↔ psycopg ↔ PostgreSQL (pgAdmin)
```

All layers are connected and working! 🎉
