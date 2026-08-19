# AWS Deployment Guide - Amazon Linux 2023

Complete guide for deploying the VBC Contract Performance FastAPI backend to AWS.

---

## 📋 Prerequisites

### AWS Resources Required
- **EC2 Instance**: Amazon Linux 2023 (t2.micro or larger)
- **RDS PostgreSQL**: Version 14+ recommended
- **Security Groups**: Properly configured for EC2 and RDS
- **VPC**: With proper subnet configuration

### Local Development Requirements
- Python 3.11+ (Python 3.14 used in development, 3.11+ works on Amazon Linux 2023)
- PostgreSQL 14+
- Git

---

## 🚀 Part 1: AWS RDS PostgreSQL Setup

### 1. Create RDS PostgreSQL Instance

**AWS Console Steps:**
1. Navigate to **RDS Console**
2. Click **Create database**
3. Choose:
   - **Engine**: PostgreSQL 14 or 15
   - **Templates**: Free tier (for testing) or Production
   - **DB Instance Identifier**: `vbc-postgres`
   - **Master username**: `admin` (or your choice)
   - **Master password**: Generate secure password
   - **DB instance class**: db.t3.micro (free tier) or larger
   - **Storage**: 20 GB SSD (General Purpose)
   - **VPC**: Same as your EC2 instance
   - **Public access**: No (recommended) or Yes (for testing)
   - **VPC security group**: Create new or select existing
   - **Database name**: `vbc_db`

4. Click **Create database**
5. **IMPORTANT**: Note down:
   - RDS Endpoint (e.g., `vbc-postgres.xxxxx.us-east-1.rds.amazonaws.com`)
   - Port: `5432`
   - Username: `admin`
   - Password: (from step 3)
   - Database name: `vbc_db`

### 2. Configure RDS Security Group

**Inbound Rules:**
- Type: PostgreSQL
- Protocol: TCP
- Port: 5432
- Source: Security group of your EC2 instance

---

## 🖥️ Part 2: EC2 Instance Setup (Amazon Linux 2023)

### 1. Launch EC2 Instance

**AWS Console Steps:**
1. Navigate to **EC2 Console**
2. Click **Launch Instance**
3. Choose:
   - **Name**: `vbc-backend-server`
   - **AMI**: Amazon Linux 2023
   - **Instance type**: t2.micro (free tier) or larger
   - **Key pair**: Create new or use existing
   - **Network settings**: Same VPC as RDS
   - **Security group**: Create new with rules below
   - **Storage**: 8 GB (default)

**Security Group Inbound Rules:**
- SSH (22): Your IP
- HTTP (80): 0.0.0.0/0 (for production with load balancer)
- Custom TCP (8000): 0.0.0.0/0 (FastAPI, or restrict to ALB)

4. Click **Launch instance**

### 2. Connect to EC2 Instance

```bash
# From your local machine
ssh -i your-key.pem ec2-user@your-ec2-public-ip
```

### 3. Install Python 3.11+ on Amazon Linux 2023

```bash
# Update system
sudo dnf update -y

# Install Python 3.11 (or 3.9+)
sudo dnf install python3.11 python3.11-pip -y

# Verify installation
python3.11 --version
# Output: Python 3.11.x

# Create symlink (optional)
sudo alternatives --install /usr/bin/python3 python3 /usr/bin/python3.11 1
```

### 4. Install System Dependencies

```bash
# Install PostgreSQL development files (required for psycopg)
sudo dnf install postgresql15-devel gcc python3.11-devel -y

# Install git
sudo dnf install git -y
```

---

## 📦 Part 3: Deploy Application

### 1. Clone Repository (or Upload Files)

**Option A: Using Git**
```bash
cd /home/ec2-user
git clone https://github.com/your-username/cts-vbc-backend.git
cd cts-vbc-backend/backend
```

**Option B: Using SCP from Local Machine**
```bash
# From your local machine
scp -i your-key.pem -r ./backend ec2-user@your-ec2-ip:/home/ec2-user/
```

### 2. Create Virtual Environment

```bash
cd /home/ec2-user/backend  # or your project path

# Create virtual environment
python3.11 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip
```

### 3. Install Python Dependencies

```bash
# Install all dependencies
pip install -r requirements.txt

# Verify critical packages
pip list | grep -E "fastapi|uvicorn|sqlalchemy|psycopg|passlib|bcrypt"
```

**Expected output:**
```
bcrypt           4.2.1
email-validator  2.2.0
fastapi          0.115.5
passlib          1.7.4
psycopg          3.2.13
psycopg-binary   3.2.13
python-dotenv    1.0.1
python-jose      3.3.0
python-multipart 0.0.17
sqlalchemy       2.0.36
uvicorn          0.32.1
```

### 4. Configure Environment Variables

```bash
# Create .env file
nano .env
```

**Add the following (replace with your actual values):**
```bash
# PostgreSQL Database Configuration
DATABASE_URL=postgresql+psycopg://admin:YOUR_RDS_PASSWORD@vbc-postgres.xxxxx.us-east-1.rds.amazonaws.com:5432/vbc_db

# JWT Authentication Configuration
# Generate secure key: python3 -c "import secrets; print(secrets.token_hex(32))"
SECRET_KEY=your_generated_64_character_hex_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS Configuration
# Replace with your actual React frontend domain
CORS_ORIGINS=https://your-frontend-domain.com,http://localhost:3000
```

**IMPORTANT Security Notes:**
- Never commit `.env` to Git
- Use AWS Secrets Manager for production secrets (recommended)
- Generate a strong SECRET_KEY: `python3 -c "import secrets; print(secrets.token_hex(32))"`
- Update CORS_ORIGINS with your actual frontend URL

**Save and exit:** `Ctrl+X`, then `Y`, then `Enter`

### 5. Set Correct File Permissions

```bash
chmod 600 .env
chmod +x app/*.py
```

### 6. Test Database Connection

```bash
# Activate venv if not already active
source venv/bin/activate

# Test connection
python3 -c "from app.database import test_connection; print('Connection OK' if test_connection() else 'Connection FAILED')"
```

**Expected:** `Connection OK`

---

## 🏃 Part 4: Run Application

### Option A: Direct Run (Testing)

```bash
# Activate virtual environment
source venv/bin/activate

# Run with uvicorn
uvicorn app.main:app --host 0.0.0.0 --port 8000

# Or with reload (development only)
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**Test from your local machine:**
```bash
curl http://your-ec2-public-ip:8000/health
```

**Expected:** `{"status":"healthy"}`

### Option B: Production Run with Gunicorn (Recommended)

**1. Install Gunicorn:**
```bash
pip install gunicorn
```

**2. Create systemd service file:**
```bash
sudo nano /etc/systemd/system/vbc-api.service
```

**Add the following:**
```ini
[Unit]
Description=VBC Contract Performance API
After=network.target

[Service]
Type=notify
User=ec2-user
Group=ec2-user
WorkingDirectory=/home/ec2-user/backend
Environment="PATH=/home/ec2-user/backend/venv/bin"
ExecStart=/home/ec2-user/backend/venv/bin/gunicorn app.main:app \
    --workers 4 \
    --worker-class uvicorn.workers.UvicornWorker \
    --bind 0.0.0.0:8000 \
    --access-logfile /var/log/vbc-api-access.log \
    --error-logfile /var/log/vbc-api-error.log \
    --log-level info
ExecReload=/bin/kill -s HUP $MAINPID
KillMode=mixed
KillSignal=SIGQUIT
PrivateTmp=true

[Install]
WantedBy=multi-user.target
```

**3. Create log files:**
```bash
sudo touch /var/log/vbc-api-access.log
sudo touch /var/log/vbc-api-error.log
sudo chown ec2-user:ec2-user /var/log/vbc-api-*.log
```

**4. Enable and start service:**
```bash
# Reload systemd
sudo systemctl daemon-reload

# Enable service (start on boot)
sudo systemctl enable vbc-api

# Start service
sudo systemctl start vbc-api

# Check status
sudo systemctl status vbc-api
```

**Expected output:**
```
● vbc-api.service - VBC Contract Performance API
     Loaded: loaded (/etc/systemd/system/vbc-api.service; enabled)
     Active: active (running)
```

**5. Useful systemd commands:**
```bash
# Stop service
sudo systemctl stop vbc-api

# Restart service
sudo systemctl restart vbc-api

# View logs
sudo journalctl -u vbc-api -f

# View application logs
tail -f /var/log/vbc-api-access.log
tail -f /var/log/vbc-api-error.log
```

---

## 🔍 Part 5: Verify Deployment

### 1. Health Check

```bash
# From EC2 instance
curl http://localhost:8000/health

# From your local machine
curl http://your-ec2-public-ip:8000/health
```

**Expected:** `{"status":"healthy"}`

### 2. Database Test

```bash
curl http://your-ec2-public-ip:8000/db-test
```

**Expected:** `{"status":"success","message":"Database connection successful",...}`

### 3. API Documentation

Open in browser:
```
http://your-ec2-public-ip:8000/docs
```

You should see the Swagger UI with all endpoints.

### 4. Test Authentication Flow

**Signup:**
```bash
curl -X POST "http://your-ec2-public-ip:8000/auth/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "name": "Test User",
    "password": "SecurePass123!",
    "role": "ACO"
  }'
```

**Login:**
```bash
curl -X POST "http://your-ec2-public-ip:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "SecurePass123!"
  }'
```

**Test /auth/me (replace TOKEN):**
```bash
curl -X GET "http://your-ec2-public-ip:8000/auth/me" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

## 🌐 Part 6: Connect React Frontend

### Update React Environment Variables

**In your React project (.env):**
```bash
# Development
REACT_APP_API_URL=http://localhost:8000

# Production
REACT_APP_API_URL=http://your-ec2-public-ip:8000
# Or with domain: https://api.your-domain.com
```

### Update Backend CORS

Make sure your `.env` on EC2 includes your frontend URL:
```bash
CORS_ORIGINS=https://your-frontend-domain.com,http://localhost:3000
```

Then restart the service:
```bash
sudo systemctl restart vbc-api
```

### React API Integration Example

```javascript
// api.js
const API_URL = process.env.REACT_APP_API_URL;

// Signup
export const signup = async (userData) => {
  const response = await fetch(`${API_URL}/auth/signup`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(userData)
  });
  return response.json();
};

// Login
export const login = async (credentials) => {
  const response = await fetch(`${API_URL}/auth/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(credentials)
  });
  const data = await response.json();
  localStorage.setItem('token', data.access_token);
  return data;
};

// Protected request
export const getMe = async () => {
  const token = localStorage.getItem('token');
  const response = await fetch(`${API_URL}/auth/me`, {
    headers: { 'Authorization': `Bearer ${token}` }
  });
  return response.json();
};
```

---

## 🔒 Part 7: Production Security Checklist

### Environment Variables
- [ ] DATABASE_URL uses RDS endpoint (not localhost)
- [ ] SECRET_KEY is a strong 64-character hex string
- [ ] .env file has permissions 600
- [ ] .env is in .gitignore (never commit)
- [ ] Consider AWS Secrets Manager for sensitive values

### Database Security
- [ ] RDS has no public access (recommended)
- [ ] RDS security group only allows EC2 security group
- [ ] Database password is strong (20+ characters)
- [ ] Enable RDS encryption at rest
- [ ] Enable automated backups

### Application Security
- [ ] CORS_ORIGINS lists only your actual frontend domains (no *)
- [ ] ACCESS_TOKEN_EXPIRE_MINUTES is reasonable (30-60 min)
- [ ] SSL/TLS enabled (use ALB with HTTPS or Let's Encrypt)
- [ ] Firewall allows only necessary ports (22, 80, 443, 8000)
- [ ] Regular security updates: `sudo dnf update -y`

### Monitoring & Logging
- [ ] CloudWatch logs enabled
- [ ] Application logs configured: `/var/log/vbc-api-*.log`
- [ ] Set up CloudWatch alarms for errors
- [ ] Monitor RDS performance metrics

---

## 🛠️ Part 8: Troubleshooting

### Issue: Cannot connect to RDS

**Solution:**
1. Check RDS security group allows EC2 security group on port 5432
2. Verify DATABASE_URL format: `postgresql+psycopg://user:pass@host:5432/dbname`
3. Test from EC2:
   ```bash
   psql -h your-rds-endpoint -U admin -d vbc_db
   ```

### Issue: Service won't start

**Solution:**
```bash
# Check service status
sudo systemctl status vbc-api

# View detailed logs
sudo journalctl -u vbc-api -n 50 --no-pager

# Check if port 8000 is in use
sudo netstat -tulpn | grep 8000

# Verify virtual environment
source venv/bin/activate
python3 -c "import fastapi, uvicorn, sqlalchemy, psycopg; print('All imports OK')"
```

### Issue: 500 errors on signup

**Solution:**
1. Check bcrypt version: `pip show bcrypt` (should be 4.2.1)
2. If 5.0.0 or higher:
   ```bash
   pip install bcrypt==4.2.1
   sudo systemctl restart vbc-api
   ```

### Issue: CORS errors from React

**Solution:**
1. Verify CORS_ORIGINS in `.env` includes your frontend URL
2. Restart service: `sudo systemctl restart vbc-api`
3. Check browser console for specific CORS error
4. Verify frontend is sending correct Content-Type header

### Issue: Database tables not created

**Solution:**
```bash
# Manually create tables
source venv/bin/activate
python3 -c "from app.database import Base, engine; Base.metadata.create_all(bind=engine); print('Tables created')"
```

---

## 📚 Part 9: Database Migrations (Production)

For production, instead of automatic table creation, use **Alembic** for migrations:

### Install Alembic
```bash
pip install alembic
pip freeze > requirements.txt
```

### Initialize Alembic
```bash
alembic init alembic
```

### Configure Alembic
Edit `alembic/env.py`:
```python
from app.database import Base
from app.models import User  # Import all models

target_metadata = Base.metadata
```

### Create Initial Migration
```bash
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

### Apply Migrations on EC2
```bash
source venv/bin/activate
alembic upgrade head
```

---

## 🔄 Part 10: Deployment Workflow

### For Code Updates

**Local → EC2:**
```bash
# 1. On local machine - commit and push
git add .
git commit -m "Update feature"
git push origin main

# 2. On EC2 - pull and restart
cd /home/ec2-user/backend
git pull origin main
source venv/bin/activate
pip install -r requirements.txt  # If dependencies changed
sudo systemctl restart vbc-api
```

### Zero-Downtime Deployment (Advanced)

Consider using:
- **AWS Elastic Load Balancer** with multiple EC2 instances
- **AWS ECS/Fargate** for containerized deployment
- **AWS Elastic Beanstalk** for simplified deployment
- **Blue-Green deployment** strategy

---

## 📊 Part 11: Performance Optimization

### Gunicorn Worker Configuration

Recommended workers: `(2 x CPU cores) + 1`

For t2.micro (1 vCPU):
```bash
--workers 3
```

For t2.small (1 vCPU):
```bash
--workers 3
```

For t2.medium (2 vCPU):
```bash
--workers 5
```

### Database Connection Pooling

Already configured in `app/database.py`:
```python
pool_size=5         # Number of permanent connections
max_overflow=10     # Additional connections if needed
pool_recycle=3600   # Recycle connections after 1 hour (important for RDS)
```

### Enable Response Compression

Add to `app/main.py`:
```python
from fastapi.middleware.gzip import GZipMiddleware

app.add_middleware(GZipMiddleware, minimum_size=1000)
```

---

## 🎯 Summary: Production Checklist

**Before Go-Live:**
- [ ] RDS PostgreSQL created and accessible
- [ ] EC2 instance launched with Amazon Linux 2023
- [ ] Python 3.11+ installed
- [ ] Application deployed and running as systemd service
- [ ] Environment variables configured (no hardcoded secrets)
- [ ] Database tables created
- [ ] All endpoints tested (signup, login, /auth/me)
- [ ] CORS configured for frontend domain
- [ ] SSL/TLS enabled (HTTPS)
- [ ] Security groups properly configured
- [ ] Monitoring and logging enabled
- [ ] Backups configured

**Post-Launch:**
- [ ] Monitor application logs
- [ ] Monitor RDS performance
- [ ] Set up CloudWatch alarms
- [ ] Regular security updates
- [ ] Test disaster recovery process

---

## 📞 Support & Resources

- **FastAPI Documentation**: https://fastapi.tiangolo.com/
- **Amazon Linux 2023 Guide**: https://docs.aws.amazon.com/linux/al2023/
- **RDS PostgreSQL**: https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/CHAP_PostgreSQL.html
- **Uvicorn Deployment**: https://www.uvicorn.org/deployment/

---

**Your FastAPI backend is now ready for production on AWS! 🚀**
