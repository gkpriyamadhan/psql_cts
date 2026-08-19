# pgAdmin 4 - Quick Visual Guide 🎯

## 🚀 Super Quick Steps

### 1. Open pgAdmin 4
- Launch the pgAdmin 4 application

### 2. Navigate to Your Table (5 clicks)
```
Click: Servers
  └─ Click: PostgreSQL 14 (or your version)
      └─ Click: Databases
          └─ Click: cts_vbc  ← YOUR DATABASE
              └─ Click: Schemas
                  └─ Click: public
                      └─ Click: Tables
                          └─ Right-click: users  ← YOUR TABLE
```

### 3. View Data
**Right-click on "users"** → **View/Edit Data** → **All Rows**

✅ Done! You'll see all signup data.

---

## 📊 What You'll See

```
╔════╦══════════════╦═══════════════════════════╦════════════════════════════════╦══════╦═══════════════════════════╗
║ id ║ name         ║ email                     ║ password_hash                  ║ role ║ created_at                ║
╠════╬══════════════╬═══════════════════════════╬════════════════════════════════╬══════╬═══════════════════════════╣
║ 1  ║ Working Now  ║ workingnow@example.com    ║ $2b$12$gMWVVUQfyyM2ROZYIa... ║ ACO  ║ 2026-08-19 10:38:46+05:30 ║
║ 2  ║ John Doe     ║ john.doe@example.com      ║ $2b$12$a8f97mZYoqUtHIBcDb... ║ ACO  ║ 2026-08-19 11:40:59+05:30 ║
║ 3  ║ Test User    ║ testuser@example.com      ║ $2b$12$tHitd.ZWKUW40ZcQLO... ║ ACO  ║ 2026-08-19 14:04:45+05:30 ║
║ 4  ║ Madhan       ║ john.smith@aco.health     ║ $2b$12$bYAvOjzisaC45BKXK/... ║ ACO  ║ 2026-08-19 14:11:17+05:30 ║
╚════╩══════════════╩═══════════════════════════╩════════════════════════════════╩══════╩═══════════════════════════╝
```

---

## 🎯 Test It Now!

### Step 1: Sign Up on Website
1. Open: http://localhost:5173
2. Click: "Don't have an account? Sign Up"
3. Fill in:
   - Name: **Test Database View**
   - Email: **viewtest@pgadmin.com**
   - Password: **Database123!**
   - Confirm Password: **Database123!**
   - Role: **CMS**
4. Click: **Sign Up**

### Step 2: View in pgAdmin
1. In pgAdmin, press **F5** (refresh)
2. You'll see a new row appear:
   ```
   ID: 5
   Name: Test Database View
   Email: viewtest@pgadmin.com
   Role: CMS
   Created: [Current timestamp]
   ```

---

## 🔄 After Every Signup

**In pgAdmin data viewer:**
- Press **F5** to refresh
- New signup appears immediately

---

## 💡 Pro Tips

### Tip 1: Keep pgAdmin Open
- Keep pgAdmin data viewer open while testing
- Just press F5 after each signup to see new users

### Tip 2: Sort by Newest First
- Click **created_at** column header
- Click again to show newest users at the top

### Tip 3: Hide Password Column
- Right-click **password_hash** column header
- Select "Hide Column" (it's long and not needed for viewing)

### Tip 4: Filter by Role
- Click **Filter** icon in toolbar
- Add: `role = 'CMS'` or `role = 'ACO'`
- See only users with that role

---

## 🎨 Visual Layout Reference

```
pgAdmin 4 Window Layout:
┌─────────────────────────────────────────────────────────────────┐
│ File  Object  Tools  Help                                       │
├──────────────┬──────────────────────────────────────────────────┤
│              │  [All Rows]  [Filtered]  [First 100]             │
│ TREE VIEW    ├──────────────────────────────────────────────────┤
│              │  Toolbar: ↻ Refresh | Filter | ⬇ Export         │
│ Servers      ├──────────────────────────────────────────────────┤
│ └─PostgreSQL │                                                  │
│   └─Databases│     DATA GRID (Spreadsheet View)                │
│     └─cts_vbc│  ┌───┬──────┬─────────┬──────────┬─────┬──────┐│
│       └─public│  │id │ name │  email  │ password │role │ ... ││
│         └─users  │   │      │         │   hash   │     │     ││
│                │  ├───┼──────┼─────────┼──────────┼─────┼──────┤│
│                │  │ 1 │ ... │  ...    │   ...    │ ACO │ ... ││
│                │  │ 2 │ ... │  ...    │   ...    │ ACO │ ... ││
│                │  └───┴──────┴─────────┴──────────┴─────┴──────┘│
└────────────────┴──────────────────────────────────────────────────┘
```

---

## 📋 Column Details

| Column | What It Shows | Example |
|--------|---------------|---------|
| **id** | User ID (auto-increment) | 1, 2, 3, 4... |
| **name** | Full name from signup | "John Doe" |
| **email** | Email from signup | "john@example.com" |
| **password_hash** | Encrypted password | "$2b$12$abc..." |
| **role** | User role | "ACO" or "CMS" |
| **created_at** | Signup timestamp | "2026-08-19 14:30:00" |

---

## ✅ Success Indicators

You know it's working when:
- ✅ You can see the **users** table in pgAdmin
- ✅ Current users (4) are displayed
- ✅ After signup on website, F5 shows new user
- ✅ All columns (id, name, email, role) are visible
- ✅ Timestamps match when you signed up

---

## 🆘 Troubleshooting

### Can't Find cts_vbc Database?
- Refresh: Right-click **Databases** → **Refresh**
- Check connection: Green plug icon on PostgreSQL server
- Verify backend is running: Should have created the database

### Can't Find users Table?
- Navigate: Databases → cts_vbc → Schemas → public → Tables
- Refresh: Right-click **Tables** → **Refresh**
- Backend must be started at least once to create tables

### No Data Showing?
- Press **F5** to refresh
- Check backend is running: http://127.0.0.1:8000
- Verify you signed up: Should get redirected to login

### Want to Delete Test Users?
**Option 1: Via pgAdmin**
- Right-click row → Delete/Drop Row
- Click **Save** (F6)

**Option 2: Via SQL**
```sql
DELETE FROM users WHERE email = 'test@example.com';
```

---

## 🎯 Current Database Info

```
Database Server: localhost:5432
Database Name: cts_vbc
Username: postgres
Password: [your password in .env]
Table: users
Current Records: 4 users
```

---

## 🔗 Related Files

- **Backend Config:** `backend/.env` (connection string)
- **Database Setup:** `backend/app/database.py`
- **User Model:** `backend/app/models.py`
- **View Script:** `backend/view_users.py` (PowerShell alternative)

---

## 🚀 Quick Command Alternative

**Don't have pgAdmin open?** Use PowerShell:

```powershell
cd C:\Users\madha\OneDrive\Desktop\CTS_VBC\backend
.\venv\Scripts\python.exe view_users.py
```

This shows the same data in your terminal!

---

**That's it! Now you can see every signup in pgAdmin 4.** 🎉

**Try it:** Sign up a new user at http://localhost:5173 → Press F5 in pgAdmin → See it appear!
