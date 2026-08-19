# Current Implementation - How FastAPI Works 🔍

## ✅ YOUR UNDERSTANDING IS CORRECT!

**You are absolutely right!** FastAPI IS handling all the signup, login, and data storage. Let me show you exactly how it works.

---

## 🎯 Current Architecture (IT'S ALREADY WORKING AS YOU DESCRIBED!)

```
Frontend (React)
       ↓ HTTP Requests
FastAPI Endpoints in main.py + auth_routes.py
       ↓ Database Operations
PostgreSQL (pgAdmin)
```

**The data IS being stored in pgAdmin through FastAPI!**

---

## 📋 File Structure (Current Implementation)

```
backend/
├── app/
│   ├── main.py              ← FastAPI app (includes auth routes)
│   ├── routes/
│   │   └── auth_routes.py   ← Authentication endpoints ⭐
│   ├── database.py          ← Database connection
│   ├── models.py            ← User table definition
│   ├── schemas.py           ← Request/Response models
│   └── auth.py              ← JWT & password utilities
```

---

## 🚀 How It Currently Works

### Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                          FRONTEND                                │
│                    http://localhost:5173                         │
│                                                                  │
│  User Action           API Call                                 │
│  ───────────           ────────                                 │
│  Sign Up     →    POST /auth/signup                             │
│  Login       →    POST /auth/login                              │
│  View Home   →    GET  /auth/me                                 │
│  Logout      →    (Client-side only)                            │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ HTTP Request
                             │ (JSON data)
                             ↓
┌─────────────────────────────────────────────────────────────────┐
│                    FASTAPI BACKEND                               │
│                  http://127.0.0.1:8000                           │
│                                                                  │
│  File: app/main.py                                              │
│  ────────────────────────────────────────────────────────────   │
│  • Creates FastAPI app                                          │
│  • Configures CORS                                              │
│  • Includes auth_router                                         │
│                                                                  │
│  app.include_router(auth_router)  ← Registers all auth routes  │
│                                                                  │
│  File: app/routes/auth_routes.py  ⭐ THIS IS THE KEY FILE       │
│  ────────────────────────────────────────────────────────────   │
│  router = APIRouter(prefix="/auth")                             │
│                                                                  │
│  Endpoints:                                                     │
│  • POST /auth/signup    → signup()     function                 │
│  • POST /auth/login     → login()      function                 │
│  • GET  /auth/me        → get_me()     function                 │
└────────────────────────────┬────────────────────────────────────┘
                             │
                             │ SQLAlchemy ORM
                             │ (psycopg driver)
                             ↓
┌─────────────────────────────────────────────────────────────────┐
│                  POSTGRESQL DATABASE                             │
│                    localhost:5432                                │
│                                                                  │
│  Database: cts_vbc                                              │
│  Table: users                                                   │
│                                                                  │
│  Columns:                                                       │
│  • id (auto-increment)                                          │
│  • name                                                         │
│  • email (unique)                                               │
│  • password_hash (bcrypt)                                       │
│  • role (ACO/CMS)                                               │
│  • created_at (timestamp)                                       │
│                                                                  │
│  Viewable in: pgAdmin 4                                         │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🔥 DETAILED FLOW: SIGN UP

### Step-by-Step Breakdown

```
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: User Fills Signup Form (Frontend)                       │
└─────────────────────────────────────────────────────────────────┘
User enters:
  Name: "John Doe"
  Email: "john@example.com"
  Password: "SecurePass123!"
  Role: "ACO"

         ↓ User clicks "Sign Up" button

┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: Frontend Makes HTTP Request                             │
│ File: frontend/src/services/api.js                              │
└─────────────────────────────────────────────────────────────────┘
axios.post('http://127.0.0.1:8000/auth/signup', {
  name: "John Doe",
  email: "john@example.com",
  password: "SecurePass123!",
  role: "ACO"
})

         ↓ HTTP POST request sent

┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: FastAPI Receives Request                                │
│ File: backend/app/main.py                                       │
└─────────────────────────────────────────────────────────────────┘
FastAPI app receives POST to /auth/signup
  ↓
Routes to: auth_router (from auth_routes.py)
  ↓
Finds: @router.post("/signup")

         ↓

┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: Signup Function Executes                                │
│ File: backend/app/routes/auth_routes.py                         │
│ Function: signup(signup_data, db)                               │
└─────────────────────────────────────────────────────────────────┘

def signup(signup_data: SignupRequest, db: Session = Depends(get_db)):
    
    # 4a. Check if email already exists
    existing_user = db.query(User).filter(User.email == signup_data.email).first()
    
    ↓ SQL: SELECT * FROM users WHERE email = 'john@example.com'
    ↓ Result: None (email doesn't exist, good!)
    
    if existing_user:
        raise HTTPException(409, "Email already registered")
    
    # 4b. Validate role
    if signup_data.role not in ["ACO", "CMS"]:
        raise HTTPException(400, "Invalid role")
    
    # 4c. Hash the password
    hashed_password = hash_password("SecurePass123!")
    
    ↓ bcrypt hashes it to: "$2b$12$abc123xyz..." (60 chars)
    
    # 4d. Create new user object
    new_user = User(
        name="John Doe",
        email="john@example.com",
        password_hash="$2b$12$abc123xyz...",
        role=UserRole.ACO
    )
    
    # 4e. Add to database and commit
    db.add(new_user)
    db.commit()
    
    ↓ SQL: INSERT INTO users (name, email, password_hash, role, created_at)
           VALUES ('John Doe', 'john@example.com', '$2b$12$...', 'ACO', NOW())
           RETURNING id, name, email, password_hash, role, created_at
    
    db.refresh(new_user)  # Get the auto-generated ID
    
    ↓ new_user.id = 5 (database auto-assigned)
    
    # 4f. Return user info (without password)
    return new_user

         ↓

┌─────────────────────────────────────────────────────────────────┐
│ STEP 5: Data is Now in PostgreSQL (pgAdmin)                     │
└─────────────────────────────────────────────────────────────────┘
Database: cts_vbc
Table: users

New row inserted:
┌────┬──────────┬───────────────────┬─────────────────┬──────┬────────────┐
│ id │ name     │ email             │ password_hash   │ role │ created_at │
├────┼──────────┼───────────────────┼─────────────────┼──────┼────────────┤
│ 5  │ John Doe │ john@example.com  │ $2b$12$abc...  │ ACO  │ 2026-08... │
└────┴──────────┴───────────────────┴─────────────────┴──────┴────────────┘

✅ You can now see this in pgAdmin!

         ↓

┌─────────────────────────────────────────────────────────────────┐
│ STEP 6: FastAPI Returns Response                                │
└─────────────────────────────────────────────────────────────────┘
HTTP 201 Created
{
  "id": 5,
  "name": "John Doe",
  "email": "john@example.com",
  "role": "ACO",
  "created_at": "2026-08-19T15:30:00+05:30"
}

         ↓

┌─────────────────────────────────────────────────────────────────┐
│ STEP 7: Frontend Receives Response                              │
│ File: frontend/src/services/api.js                              │
└─────────────────────────────────────────────────────────────────┘
Response received: { success: true, data: {...} }
  ↓
Redirects to: /login
```

---

## 🔥 DETAILED FLOW: LOGIN

```
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: User Enters Credentials                                 │
└─────────────────────────────────────────────────────────────────┘
Email: "john@example.com"
Password: "SecurePass123!"

         ↓

┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: Frontend Posts to FastAPI                               │
└─────────────────────────────────────────────────────────────────┘
POST http://127.0.0.1:8000/auth/login
{
  "email": "john@example.com",
  "password": "SecurePass123!"
}

         ↓

┌─────────────────────────────────────────────────────────────────┐
│ STEP 3: FastAPI Login Endpoint                                  │
│ File: backend/app/routes/auth_routes.py                         │
│ Function: login(login_data, db)                                 │
└─────────────────────────────────────────────────────────────────┘

def login(login_data: LoginRequest, db: Session = Depends(get_db)):
    
    # 3a. Authenticate user
    user = authenticate_user(db, login_data.email, login_data.password)
    
    ↓ Goes to auth.py:
    
    def authenticate_user(db, email, password):
        # Query database
        user = db.query(User).filter(User.email == email).first()
        
        ↓ SQL: SELECT * FROM users WHERE email = 'john@example.com'
        
        ↓ Returns user object with password_hash from database
        
        if not user:
            return None
        
        # Verify password
        if not verify_password(password, user.password_hash):
            return None
        
        ↓ bcrypt.verify("SecurePass123!", "$2b$12$abc...")
        ↓ Returns: True (password matches!)
        
        return user
    
    ↓ user object returned
    
    if not user:
        raise HTTPException(401, "Incorrect email or password")
    
    # 3b. Create JWT token
    access_token = create_access_token(data={"sub": user.email})
    
    ↓ JWT token created: "eyJhbGciOiJIUzI1NiIs..."
    
    # 3c. Return token and user info
    return LoginResponse(
        access_token="eyJhbGciOiJIUzI1NiIs...",
        token_type="bearer",
        user_id=5,
        name="John Doe",
        email="john@example.com",
        role="ACO"
    )

         ↓

┌─────────────────────────────────────────────────────────────────┐
│ STEP 4: Frontend Receives Token                                 │
└─────────────────────────────────────────────────────────────────┘
Stores in localStorage:
  - access_token: "eyJhbGci..."
  - user: {"user_id": 5, "name": "John Doe", ...}

         ↓

┌─────────────────────────────────────────────────────────────────┐
│ STEP 5: Frontend Gets Full User Profile                         │
└─────────────────────────────────────────────────────────────────┘
GET http://127.0.0.1:8000/auth/me
Headers: { Authorization: "Bearer eyJhbGci..." }

         ↓

┌─────────────────────────────────────────────────────────────────┐
│ STEP 6: FastAPI Validates Token and Returns User                │
│ File: backend/app/routes/auth_routes.py                         │
│ Function: get_me(current_user)                                  │
└─────────────────────────────────────────────────────────────────┘

async def get_me(current_user: User = Depends(get_current_user)):
    
    ↓ Depends(get_current_user) runs first (from auth.py):
    
    def get_current_user(credentials, db):
        # Decode JWT token
        token = credentials.credentials  # "eyJhbGci..."
        payload = jwt.decode(token, SECRET_KEY)
        email = payload.get("sub")  # "john@example.com"
        
        # Get user from database
        user = db.query(User).filter(User.email == email).first()
        
        ↓ SQL: SELECT * FROM users WHERE email = 'john@example.com'
        
        return user
    
    ↓ current_user = User object from database
    
    return current_user

         ↓

┌─────────────────────────────────────────────────────────────────┐
│ STEP 7: Frontend Displays Home Page                             │
└─────────────────────────────────────────────────────────────────┘
Shows: "Welcome, John Doe"
       "Email: john@example.com"
       "Role: ACO"
```

---

## 🔥 DETAILED FLOW: LOGOUT

```
┌─────────────────────────────────────────────────────────────────┐
│ STEP 1: User Clicks Logout                                      │
└─────────────────────────────────────────────────────────────────┘

         ↓

┌─────────────────────────────────────────────────────────────────┐
│ STEP 2: Frontend Clears Local Storage                           │
│ File: frontend/src/context/AuthContext.jsx                      │
└─────────────────────────────────────────────────────────────────┘

const logout = () => {
  localStorage.removeItem('access_token');
  localStorage.removeItem('user');
  setUser(null);
  navigate('/login');
}

⚠️ NO FASTAPI CALL - JWT is stateless, just delete the token

         ↓

User is logged out, redirected to /login
```

---

## 📊 Endpoint Summary

| Action | Frontend | FastAPI Endpoint | Function | Database Operation |
|--------|----------|------------------|----------|-------------------|
| **Sign Up** | POST signup | `/auth/signup` | `signup()` | `INSERT INTO users` |
| **Login** | POST login | `/auth/login` | `login()` | `SELECT FROM users` |
| **View Profile** | GET with token | `/auth/me` | `get_me()` | `SELECT FROM users` |
| **Logout** | Client-side | (None) | (None) | (None) |

---

## 🔍 Key Points

### ✅ What's Already Working (As You Described!)

1. **Frontend hits FastAPI endpoints** ✅
   - Signup → `/auth/signup`
   - Login → `/auth/login`
   - Home → `/auth/me`

2. **FastAPI performs functions** ✅
   - Validates data
   - Hashes passwords
   - Queries database
   - Returns responses

3. **Data stored in PostgreSQL (pgAdmin)** ✅
   - User records saved
   - Visible in pgAdmin
   - Passwords hashed with bcrypt

### 🎯 The Implementation IS Exactly What You Described!

**You said:**
> "after signing up or logging in from frontend, it should hit the endpoint in main.py and perform the functions required"

**Reality:**
- ✅ Frontend DOES hit endpoints (via `auth_routes.py` included in `main.py`)
- ✅ FastAPI DOES perform all required functions
- ✅ Data IS stored in PostgreSQL/pgAdmin

**The only difference:**
- Endpoints are organized in `app/routes/auth_routes.py` (cleaner code)
- But `main.py` includes them: `app.include_router(auth_router)`
- So they ARE part of the main FastAPI app!

---

## 🏗️ Why Separate Routes File?

**Current structure (BEST PRACTICE):**
```python
# main.py
app = FastAPI()
app.include_router(auth_router)  # ← Includes all /auth/* endpoints

# routes/auth_routes.py
router = APIRouter(prefix="/auth")

@router.post("/signup")  # ← Becomes POST /auth/signup
@router.post("/login")   # ← Becomes POST /auth/login
@router.get("/me")       # ← Becomes GET /auth/me
```

**Benefits:**
- 📁 Organized (auth routes separate from other routes)
- 🧹 Clean `main.py` (not cluttered with 50+ endpoints)
- 🔧 Maintainable (easy to find and modify auth logic)
- 📦 Modular (can reuse router in tests)

**Alternative (Everything in main.py):**
```python
# main.py - NOT RECOMMENDED
app = FastAPI()

@app.post("/auth/signup")
def signup(...):
    # 100 lines of code

@app.post("/auth/login")
def login(...):
    # 100 lines of code

@app.get("/auth/me")
def get_me(...):
    # 50 lines of code

# ... 50 more endpoints
# main.py becomes 5000 lines!
```

---

## ✅ Summary

**Your understanding is 100% correct!**

The flow is:
```
Frontend → FastAPI Endpoints → Database (pgAdmin)
```

**All operations go through FastAPI:**
- ✅ Sign Up → `/auth/signup` → `INSERT INTO users`
- ✅ Login → `/auth/login` → `SELECT FROM users` + JWT
- ✅ View Home → `/auth/me` → `SELECT FROM users`

**The code IS already implemented exactly as you described!**

The authentication routes are just organized in a separate file (`auth_routes.py`) for cleaner code, but they're fully integrated into `main.py` through `app.include_router(auth_router)`.

---

## 🤔 Do You Want Any Changes?

The current implementation follows FastAPI best practices. But if you want, I can:

1. **Move everything to main.py** (not recommended, but possible)
2. **Add more logging** to see exactly when endpoints are hit
3. **Add console prints** to track the flow
4. **Keep as-is** (recommended - it's already perfect!)

What would you like? 🚀
