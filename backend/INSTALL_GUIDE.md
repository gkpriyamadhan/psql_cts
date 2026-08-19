# Quick Installation Guide (Python 3.14 + Windows)

This project uses **psycopg 3** which is fully compatible with Python 3.14 on Windows without requiring Microsoft Visual C++ Build Tools.

## Step-by-Step Installation

### Step 1: Navigate to Backend Directory
```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
```

### Step 2: Install Dependencies
```powershell
pip install -r requirements.txt
```

This will install:
- FastAPI (web framework)
- Uvicorn (ASGI server)
- SQLAlchemy (ORM)
- psycopg[binary] 3.2.13 (PostgreSQL driver - Python 3.14 compatible)
- python-dotenv (environment variables)

### Step 3: Create PostgreSQL Database

Open PostgreSQL command line (psql) or pgAdmin and run:
```sql
CREATE DATABASE vbc_db;
```

Or if you want a dedicated user:
```sql
CREATE USER vbc_user WITH PASSWORD 'your_secure_password';
CREATE DATABASE vbc_db OWNER vbc_user;
```

### Step 4: Configure Database Connection

Edit the `.env` file in the backend directory:
```
DATABASE_URL=postgresql+psycopg://postgres:your_password@localhost:5432/vbc_db
```

**Important:** Use `postgresql+psycopg://` prefix (not `postgresql://`)

Replace:
- `postgres` with your PostgreSQL username
- `your_password` with your PostgreSQL password
- `vbc_db` with your database name (if different)

### Step 5: Start the Server
```powershell
uvicorn app.main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### Step 6: Test the Endpoints

Open your browser and test these URLs:

1. **API Root** - http://127.0.0.1:8000/
   - Expected: `{"message": "VBC Command Center API is running"}`

2. **Health Check** - http://127.0.0.1:8000/health
   - Expected: `{"status": "healthy"}`

3. **Database Connection Test** - http://127.0.0.1:8000/db-test
   - Expected: `{"status": "success", "message": "Database connection successful", ...}`

4. **Database Session Test** - http://127.0.0.1:8000/db-session-test
   - Expected: Shows current database name and PostgreSQL version

5. **Interactive API Docs** - http://127.0.0.1:8000/docs
   - Expected: Swagger UI with all endpoints

## Troubleshooting

### Error: "No module named 'psycopg'"
- Run: `pip install psycopg[binary]==3.2.13`

### Error: "DATABASE_URL environment variable is not set"
- Check that `.env` file exists in `backend` directory
- Verify `DATABASE_URL` is defined in `.env`
- Make sure you're running uvicorn from the `backend` directory

### Error: "could not connect to server"
- Verify PostgreSQL is running
- Check Windows Services for "postgresql" service
- Try: `psql -U postgres` to test PostgreSQL is accessible

### Error: "password authentication failed"
- Double-check username and password in `.env`
- Make sure there are no extra spaces in the DATABASE_URL

### Error: "database does not exist"
- Run: `CREATE DATABASE vbc_db;` in PostgreSQL
- Verify database name matches the one in DATABASE_URL

### Database URL Format
✅ Correct: `postgresql+psycopg://user:pass@localhost:5432/vbc_db`
❌ Wrong: `postgresql://user:pass@localhost:5432/vbc_db` (missing +psycopg)

## Next Steps

Once all tests pass:
1. ✅ Database connection is working
2. ✅ All existing endpoints are functional
3. 🔜 Ready to implement user authentication
4. 🔜 Create database models
5. 🔜 Implement signup/login endpoints

## Summary of Changes from psycopg2-binary

- ✅ Replaced `psycopg2-binary` with `psycopg[binary]`
- ✅ Updated DATABASE_URL format to `postgresql+psycopg://`
- ✅ No C++ compiler required
- ✅ Full Python 3.14 compatibility
- ✅ All existing endpoints preserved
