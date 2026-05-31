# Quick Start Guide

## 🚀 Get Running in 5 Minutes

### Step 1: Local Setup (Linux/Mac)
```bash
cd student-result-system
bash setup.sh
```

### Step 2: Local Setup (Windows)
```bash
cd student-result-system
setup.bat
```

### Step 3: Configure Database
```bash
# Edit .env file with your database credentials
# Default in development:
DATABASE_URL=mysql+pymysql://root:root@localhost:3306/student_result_db
```

### Step 4: Create Database
```bash
mysql -u root -p
CREATE DATABASE student_result_db;
EXIT;
```

### Step 5: Run Application
```bash
python app.py
```

### Step 6: Login
- **URL**: http://localhost:5000
- **Email**: admin@example.com
- **Password**: admin123

---

## 🐳 Get Running with Docker

### One Command Setup
```bash
docker-compose up -d
```

### Access Application
- Application: http://localhost:5000
- Database: localhost:3306

### Stop Everything
```bash
docker-compose down
```

---

## 📚 Documentation Roadmap

| Need | Go To |
|------|-------|
| Setup & features | [README.md](README.md) |
| Deploy to cloud | [DEPLOYMENT.md](DEPLOYMENT.md) |
| API endpoints | [API_DOCUMENTATION.md](API_DOCUMENTATION.md) |
| Project overview | [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) |
| File structure | [FILE_STRUCTURE.txt](FILE_STRUCTURE.txt) |

---

## 👤 Default User Accounts

### Admin
```
Email: admin@example.com
Password: admin123
Role: Admin
```
⚠️ **IMPORTANT**: Create a new admin account and delete this one in production!

### Demo Students
Created automatically when running `init_db.py`:
- John Doe (Roll: 001)
- Jane Smith (Roll: 002)
- Robert Johnson (Roll: 003)
- Emily Brown (Roll: 004)

---

## 🎯 What You Can Do

### As Admin
1. ✅ Login to dashboard
2. ✅ Add students
3. ✅ Add subjects
4. ✅ Upload marks
5. ✅ View student marks
6. ✅ Generate results
7. ✅ View statistics

### As Student
1. ✅ Register account
2. ✅ Login to account
3. ✅ View dashboard
4. ✅ View results
5. ✅ View profile
6. ✅ See grade breakdown

---

## 🔧 Common Commands

### Virtual Environment (Local)
```bash
# Activate (Linux/Mac)
source venv/bin/activate

# Activate (Windows)
venv\Scripts\activate

# Deactivate
deactivate
```

### Database Setup
```bash
# Create database
mysql -u root -p -e "CREATE DATABASE student_result_db;"

# Reset database
mysql -u root -p -e "DROP DATABASE student_result_db; CREATE DATABASE student_result_db;"
```

### Docker Commands
```bash
# Start services
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs -f web

# Rebuild images
docker-compose build --no-cache

# Execute command in container
docker-compose exec web python init_db.py
```

### Python Commands
```bash
# Initialize database with sample data
python init_db.py

# Run development server
python app.py

# Install dependencies
pip install -r requirements.txt

# Freeze dependencies
pip freeze > requirements.txt
```

---

## 📋 File Checklist

Before deployment, ensure you have:

```
✅ .env file (created from .env.example)
✅ Dockerfile
✅ docker-compose.yml
✅ nginx.conf
✅ requirements.txt
✅ All Python files (app.py, config.py, models/*, routes/*, services/*)
✅ All templates (templates/*.html)
✅ Documentation files (README.md, DEPLOYMENT.md, etc.)
```

---

## 🐛 Troubleshooting

### Port Already in Use
```bash
# Check what's using port 5000
lsof -i :5000

# Kill the process
kill -9 <PID>

# Or change port in docker-compose.yml
```

### Database Connection Failed
```bash
# Check MySQL is running
mysql -u root -p -e "SELECT 1;"

# Verify .env DATABASE_URL
cat .env | grep DATABASE_URL

# Test connection manually
python -c "from app import db; print('OK')"
```

### Can't Login
```bash
# Reset admin password by reinitializing database
python init_db.py

# Or directly update in database
mysql -u root -p student_result_db
UPDATE users SET password_hash='...' WHERE email='admin@example.com';
```

### Docker Issues
```bash
# Stop and remove everything
docker-compose down -v

# Rebuild from scratch
docker-compose build --no-cache

# Start fresh
docker-compose up -d
```

---

## 🔐 Security Setup

### Change Default Password
1. Login as admin (admin@example.com / admin123)
2. Create new admin account
3. Delete default admin account
4. Create strong password

### Generate Secure SECRET_KEY
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Then update in `.env`:
```env
SECRET_KEY=your-generated-secret-key
```

### Enable HTTPS (Production)
1. Get SSL certificate (Let's Encrypt)
2. Update nginx.conf with SSL config
3. Forward HTTP to HTTPS

---

## 📊 Database Info

### Tables
- `users` - User accounts
- `students` - Student profiles
- `subjects` - School subjects
- `marks` - Student marks per subject
- `results` - Calculated results

### Default Max Marks Per Subject
- 100 marks (configurable)

### Grade Scale
- A: 90-100
- B: 80-89
- C: 70-79
- D: 60-69
- F: <60

---

## 🌐 Accessing Application

### Local
- HTTP: http://localhost:5000
- Nginx: http://localhost

### Docker
- App: http://localhost:5000
- Nginx: http://localhost
- DB: localhost:3306

### Production (AWS/GCP/Heroku)
- Your domain: https://your-domain.com

---

## 📱 UI Features

### Login Page
- Clean, modern design
- Demo credentials shown
- Registration link
- Password input with validation

### Admin Dashboard
- Statistics cards (students, subjects, marks)
- Quick action buttons
- Recent students table
- Navigation sidebar

### Student Dashboard
- Welcome greeting
- Result summary cards
- Grade level indicator
- Quick action buttons

### Marks Page
- Subject-wise breakdown
- Progress bars
- Percentage for each subject
- Grade scale reference

---

## 🚢 Deployment Quick Links

### AWS
1. [EC2 + RDS Setup](DEPLOYMENT.md#aws-deployment)
2. [ECS Deployment](DEPLOYMENT.md#option-2-ecs-elastic-container-service)

### Google Cloud
1. [Cloud Run](DEPLOYMENT.md#option-1-cloud-run)
2. [Compute Engine](DEPLOYMENT.md#option-2-compute-engine)

### Heroku
- [Heroku Deployment](DEPLOYMENT.md#heroku-deployment)

### DigitalOcean
- [DigitalOcean Setup](DEPLOYMENT.md#digitalocean-deployment)

---

## 💡 Tips

### Development
- Use `FLASK_ENV=development` for auto-reload
- Use `DEBUG=True` for detailed error messages
- Check `docker-compose logs -f web` for errors

### Performance
- Database indexes on frequently queried fields
- Static file caching (30 days)
- Rate limiting (10 req/sec default)
- Connection pooling enabled

### Security
- Passwords hashed with Werkzeug
- Session cookies HttpOnly
- CSRF protection ready
- SQL injection prevention (ORM)

---

## 📞 Support

### Check Logs
```bash
# Application logs
docker-compose logs -f web

# Database logs
docker-compose logs -f db

# Nginx logs
docker-compose logs -f nginx
```

### Common Issues

**Issue**: Can't connect to database
- Solution: Check DATABASE_URL in .env

**Issue**: Login fails
- Solution: Run `python init_db.py` to reset

**Issue**: Port 5000 in use
- Solution: Kill process or change port

**Issue**: Docker containers won't start
- Solution: Run `docker-compose down -v` then `docker-compose up -d`

---

## 🎓 Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Docs](https://docs.sqlalchemy.org/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Docker Docs](https://docs.docker.com/)
- [Nginx Config](https://nginx.org/en/docs/)

---

## ✅ Next Steps

1. ✅ Run locally (bash setup.sh)
2. ✅ Login with admin credentials
3. ✅ Add a few students and subjects
4. ✅ Upload marks
5. ✅ View results as student
6. ✅ Deploy to cloud (see DEPLOYMENT.md)

---

**Happy Learning! 🚀**

For detailed information, see [README.md](README.md)
