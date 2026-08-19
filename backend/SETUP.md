# Backend Setup Guide

## PostgreSQL Connection Setup

**Note:** This project uses **psycopg 3** (`psycopg[binary]`), which works with Python 3.14 on Windows without requiring Microsoft Visual C++ Build Tools.

### 1. Install Dependencies

From the `backend` directory, install the required packages:

```bash
pip install -r requirements.txt
```

### 2. Set Up PostgreSQL Database

#### Option A: Using pgAdmin or PostgreSQL CLI

1. Open PostgreSQL (psql, pgAdmin, or your preferred tool)
2. Create a new database:

```sql
CREATE DATABASE vbc_db;
```

3. (Optional) Create a dedicated user:

```sql
CREATE USER vbc_user WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE vbc_db TO vbc_user;
```

#### Option B: Using Command Line (psql)

```bash
psql -U postgres
CREATE DATABASE vbc_db;
\q
```

### 3. Configure Environment Variables

Edit the `.env` file in the `backend` directory and update the `DATABASE_URL`:

```
DATABASE_URL=postgresql+psycopg://username:password@localhost:5432/vbc_db
```

**Important:** Note the `postgresql+psycopg://` prefix (not just `postgresql://`) - this is required for psycopg 3.

Replace:
- `username` - Your PostgreSQL username (e.g., `postgres` or `vbc_user`)
- `password` - Your PostgreSQL password
- `vbc_db` - Your database name (if you chose a different name)

**Important:** Never commit the `.env` file with real credentials to git!

### 4. Run the Application

From the `backend` directory:

```bash
uvicorn app.main:app --reload
```

### 5. Test the Database Connection

Open your browser or use curl to test these endpoints:

1. **Basic health check:**
   ```
   http://localhost:8000/health
   ```

2. **Database connection test:**
   ```
   http://localhost:8000/db-test
   ```

3. **Database session test:**
   ```
   http://localhost:8000/db-session-test
   ```

4. **API documentation:**
   ```
   http://localhost:8000/docs
   ```

### Expected Results

If everything is configured correctly:

- `/health` should return: `{"status": "healthy"}`
- `/db-test` should return: `{"status": "success", "message": "Database connection successful", ...}`
- `/db-session-test` should return database name and PostgreSQL version

### Troubleshooting

#### Error: "DATABASE_URL environment variable is not set"
- Make sure the `.env` file exists in the `backend` directory
- Check that `DATABASE_URL` is properly defined in `.env`

#### Error: "could not connect to server"
- Verify PostgreSQL is running
- Check the host and port in your `DATABASE_URL`
- Make sure PostgreSQL is accepting connections

#### Error: "password authentication failed"
- Verify username and password in `DATABASE_URL`
- Check PostgreSQL user permissions

#### Error: "database does not exist"
- Create the database using the SQL commands above
- Make sure the database name in `DATABASE_URL` matches the created database

## Project Structure

```
backend/
├── .env                    # Environment variables (DO NOT COMMIT)
├── requirements.txt        # Python dependencies
├── SETUP.md               # This file
└── app/
    ├── __init__.py        # Python package marker
    ├── main.py            # FastAPI application & routes
    └── database.py        # Database configuration & session management
```

## Next Steps

After confirming the database connection works:

1. Create database models (User, Contract, etc.)
2. Implement authentication (signup, login, JWT)
3. Create API endpoints for your VBC application
4. Set up Alembic for database migrations (optional but recommended)

## Notes

- The existing endpoints (`/` and `/health`) remain unchanged
- `database.py` uses SQLAlchemy's dependency injection pattern
- Connection pooling is enabled with `pool_pre_ping=True` for reliability
- All database credentials are stored in `.env` (not in code)
