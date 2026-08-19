# How to View Signup Data in pgAdmin 4 📊

## Current Database State

**Database:** cts_vbc  
**Table:** users  
**Current Records:** 4 users

```
ID    Name                      Email                                    Role      
==================================================================================
1     Working Now               workingnow@example.com                   ACO       
2     John Doe                  john.doe@example.com                     ACO       
3     Test User                 testuser@example.com                     ACO       
4     Madhan                    john.smith@aco.health                    ACO       
```

---

## 📋 Step-by-Step Guide to View Data in pgAdmin 4

### Step 1: Open pgAdmin 4

1. Open **pgAdmin 4** application on your computer
2. You'll see the pgAdmin interface with a server tree on the left

---

### Step 2: Connect to PostgreSQL Server

1. In the left sidebar, expand **Servers**
2. You should see **PostgreSQL 14** (or your version number)
3. If prompted for a password, enter your PostgreSQL master password
4. The server should show a green plug icon when connected

---

### Step 3: Navigate to Your Database

```
Servers
  └── PostgreSQL 14 (or your version)
      └── Databases
          └── cts_vbc  ← Your VBC database
              └── Schemas
                  └── public
                      └── Tables
                          └── users  ← Your users table
```

**Detailed Navigation:**
1. Expand **Servers** → **PostgreSQL**
2. Expand **Databases**
3. Find and expand **cts_vbc** (your database)
4. Expand **Schemas**
5. Expand **public**
6. Expand **Tables**
7. You should see **users** table

---

### Step 4: View Table Data (Method 1 - View All Rows)

**Right-click on `users` table** and select one of these options:

**Option A: View/Edit Data → All Rows**
- Shows all users in the table
- Click: **users** (right-click) → **View/Edit Data** → **All Rows**
- This opens a data viewer showing all columns and rows

**Option B: View/Edit Data → First 100 Rows**
- Shows first 100 rows (useful for large tables)
- Click: **users** (right-click) → **View/Edit Data** → **First 100 Rows**

---

### Step 5: View Table Structure (Optional)

To see the table structure (columns, data types, constraints):

**Right-click on `users` table** → **Properties**

You'll see:
- **Columns Tab:** Shows all columns (id, name, email, password_hash, role, created_at)
- **Constraints Tab:** Shows unique constraints, primary key
- **SQL Tab:** Shows the CREATE TABLE statement

---

### Step 6: Run Custom SQL Query (Advanced)

If you want to write your own SQL queries:

1. **Right-click on `cts_vbc` database** → **Query Tool**
2. In the Query Editor, type:

```sql
-- View all users (without password hash)
SELECT id, name, email, role, created_at 
FROM users 
ORDER BY id;
```

3. Click **Execute (F5)** or press **F5**
4. Results appear in the **Data Output** pane below

---

## 🎯 What You'll See in pgAdmin

### Column Descriptions

| Column | Type | Description |
|--------|------|-------------|
| **id** | integer | Auto-incrementing user ID (Primary Key) |
| **name** | varchar | User's full name |
| **email** | varchar | User's email (Unique) |
| **password_hash** | varchar | Bcrypt hashed password (never plain text) |
| **role** | varchar(3) | User role: 'ACO' or 'CMS' |
| **created_at** | timestamp | When the user signed up |

### Example Data View

When you open "View/Edit Data → All Rows", you'll see:

```
┌────┬──────────────┬────────────────────────────┬─────────────────────────────────────┬──────┬──────────────────────────┐
│ id │ name         │ email                      │ password_hash                       │ role │ created_at               │
├────┼──────────────┼────────────────────────────┼─────────────────────────────────────┼──────┼──────────────────────────┤
│ 1  │ Working Now  │ workingnow@example.com     │ $2b$12$gMWVVUQfyyM2ROZYIag6zOr... │ ACO  │ 2026-08-19 10:38:46+05:30│
│ 2  │ John Doe     │ john.doe@example.com       │ $2b$12$a8f97mZYoqUtHIBcDbfhpuX... │ ACO  │ 2026-08-19 11:40:59+05:30│
│ 3  │ Test User    │ testuser@example.com       │ $2b$12$tHitd.ZWKUW40ZcQLOPQQec... │ ACO  │ 2026-08-19 14:04:45+05:30│
│ 4  │ Madhan       │ john.smith@aco.health      │ $2b$12$bYAvOjzisaC45BKXK/OpPO9... │ ACO  │ 2026-08-19 14:11:17+05:30│
└────┴──────────────┴────────────────────────────┴─────────────────────────────────────┴──────┴──────────────────────────┘
```

---

## 🧪 Test: Sign Up a New User and View in pgAdmin

### Step 1: Sign Up a New User

1. Open: **http://localhost:5173**
2. Click: **"Don't have an account? Sign Up"**
3. Fill in the form:
   ```
   Name: Your Test Name
   Email: yourtest@example.com
   Password: TestPassword123!
   Confirm Password: TestPassword123!
   Role: CMS (to make it different from others)
   ```
4. Click: **Sign Up**
5. You should be redirected to Login

### Step 2: Refresh pgAdmin to See New User

**Method 1: Refresh the data view**
- If you already have "View/Edit Data" open
- Click the **Refresh (↻)** button in the toolbar
- Or press **F5**

**Method 2: Re-open the data view**
- Close the data viewer
- Right-click **users** table → **View/Edit Data** → **All Rows**

### Step 3: Verify New User

You should now see **5 users** with your new user having:
- ✅ A new **ID** (probably 5)
- ✅ Your entered **name**
- ✅ Your entered **email**
- ✅ **Role** = CMS (if you selected CMS)
- ✅ **created_at** = current timestamp
- ✅ **password_hash** = bcrypt hash starting with `$2b$12$`

---

## 🔍 Useful SQL Queries for pgAdmin Query Tool

### Query 1: View All Users (Simple)
```sql
SELECT id, name, email, role, created_at 
FROM users 
ORDER BY created_at DESC;
```

### Query 2: Count Users by Role
```sql
SELECT role, COUNT(*) as total_users
FROM users
GROUP BY role;
```

### Query 3: Find User by Email
```sql
SELECT id, name, email, role, created_at
FROM users
WHERE email = 'yourtest@example.com';
```

### Query 4: Recently Registered Users (Last 24 hours)
```sql
SELECT id, name, email, role, created_at
FROM users
WHERE created_at >= NOW() - INTERVAL '24 hours'
ORDER BY created_at DESC;
```

### Query 5: Check for Duplicate Emails (Should return 0)
```sql
SELECT email, COUNT(*) as count
FROM users
GROUP BY email
HAVING COUNT(*) > 1;
```

---

## 📊 Alternative: View via SQL Query Tool

If you prefer SQL over the GUI:

1. **Right-click on `cts_vbc` database**
2. Select **Query Tool**
3. Type this query:

```sql
-- Complete user information
SELECT 
    id,
    name,
    email,
    role,
    created_at,
    CASE 
        WHEN created_at >= NOW() - INTERVAL '1 hour' THEN 'Just now'
        WHEN created_at >= NOW() - INTERVAL '24 hours' THEN 'Today'
        ELSE 'Earlier'
    END as registered
FROM users
ORDER BY id;
```

4. Press **F5** or click **Execute/Refresh**
5. View results in the **Data Output** pane

---

## 🎨 pgAdmin Tips

### Tip 1: Adjust Column Width
- Hover between column headers
- Drag to resize columns
- Double-click to auto-fit

### Tip 2: Sort Data
- Click any column header to sort ascending
- Click again to sort descending

### Tip 3: Filter Data
- Click the **Filter** icon in the toolbar
- Add conditions like: `role = 'CMS'`
- Click **OK** to apply filter

### Tip 4: Export Data
- Click **Download as CSV (F8)** in the toolbar
- Choose location and filename
- Opens in Excel or any CSV viewer

### Tip 5: Refresh Data
- Press **F5** to reload data
- Useful after signing up new users on the website

---

## 🔐 Security Note

**Why you see password_hash instead of password:**

The `password_hash` column contains bcrypt-hashed passwords like:
```
$2b$12$tHitd.ZWKUW40ZcQLOPQQecnzb2AmfQIpb8fpXz5mRkfikppAAGD6
```

**This is secure because:**
- ✅ You can't reverse it to get the original password
- ✅ Even identical passwords have different hashes (salt)
- ✅ Comparison is done using bcrypt.verify(), not string comparison
- ✅ Industry standard security practice

**Example:**
- User A password: `SecurePass123!` → Hash: `$2b$12$abc123...`
- User B password: `SecurePass123!` → Hash: `$2b$12$xyz789...` (different!)

---

## 🚀 Quick Access Summary

### To View All Users:
```
Right-click users table → View/Edit Data → All Rows
```

### To Run Custom Query:
```
Right-click cts_vbc database → Query Tool → Type SQL → F5
```

### To Refresh After Signup:
```
F5 in data viewer OR close and re-open
```

---

## 📸 Screenshot Guide

### What to Look For in pgAdmin:

1. **Left Sidebar Navigation:**
   ```
   Servers → PostgreSQL → Databases → cts_vbc → 
   Schemas → public → Tables → users
   ```

2. **Right-Click Context Menu:**
   - View/Edit Data
   - Properties
   - Refresh
   - Query Tool

3. **Data Grid View:**
   - Spreadsheet-like interface
   - Column headers: id, name, email, password_hash, role, created_at
   - Rows: Your users
   - Toolbar: Refresh, Filter, Export, etc.

---

## ✅ Verification Checklist

After signing up a new user on http://localhost:5173:

- [ ] Open pgAdmin 4
- [ ] Navigate to: cts_vbc → public → Tables → users
- [ ] Right-click users → View/Edit Data → All Rows
- [ ] Press F5 to refresh
- [ ] Verify new row appears with:
  - [ ] New incremented ID
  - [ ] Correct name
  - [ ] Correct email
  - [ ] Correct role (ACO or CMS)
  - [ ] Current timestamp in created_at
  - [ ] Password hash starting with `$2b$12$`

---

## 🎯 Quick Test Command

You can also verify from PowerShell:

```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\venv\Scripts\python.exe view_users.py
```

This script shows all users in a formatted table without opening pgAdmin.

---

**Current database location:** localhost:5432  
**Database name:** cts_vbc  
**Table name:** users  
**Connection string:** postgresql+psycopg://postgres:2006@localhost:5432/cts_vbc

Now go ahead and sign up a new user on the website, then refresh pgAdmin to see it appear! 🚀
