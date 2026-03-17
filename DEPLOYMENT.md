# Deployment Guide - Student Result Management System

Complete guide for deploying the application to various cloud platforms.

## Table of Contents
1. [Local Development](#local-development)
2. [Docker Deployment](#docker-deployment)
3. [AWS Deployment](#aws-deployment)
4. [Google Cloud Deployment](#google-cloud-deployment)
5. [Heroku Deployment](#heroku-deployment)
6. [Production Checklist](#production-checklist)

---

## Local Development

### Setup Instructions

```bash
# 1. Clone repository
git clone <repo-url>
cd student-result-system

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup environment
cp .env.example .env
# Edit .env with your local database credentials

# 5. Create database
mysql -u root password
CREATE DATABASE student_result_db;
EXIT;

# 6. Run application
python app.py
```

**Access**: http://localhost:5000

**Default Credentials**:
- Email: admin@example.com
- Password: admin123

---

## Docker Deployment

### Prerequisites
- Docker 20.10+
- Docker Compose 2.0+

### Quick Start

```bash
# 1. Clone repository
git clone <repo-url>
cd student-result-system

# 2. Start services
docker-compose up -d

# 3. Check status
docker-compose ps

# 4. View logs
docker-compose logs -f web
```

**Access**:
- Application: http://localhost:5000
- Nginx Proxy: http://localhost
- MySQL: localhost:3306

### Custom Configuration

Edit `docker-compose.yml`:

```yaml
environment:
  FLASK_ENV: production
  DATABASE_URL: mysql+pymysql://user:password@db:3306/database
  SECRET_KEY: your-secure-key-here
```

### Cleanup

```bash
# Stop all services
docker-compose down

# Remove volumes
docker-compose down -v

# Rebuild services
docker-compose build --no-cache
docker-compose up -d
```

---

## AWS Deployment

### Option 1: EC2 + RDS

#### Step 1: Launch EC2 Instance
1. Go to AWS EC2 Console
2. Click "Launch Instances"
3. Select "Ubuntu Server 22.04 LTS"
4. Instance type: t3.medium
5. Configure security group:
   - SSH: Port 22 (your IP)
   - HTTP: Port 80 (0.0.0.0)
   - HTTPS: Port 443 (0.0.0.0)

#### Step 2: Create RDS Database
1. Go to RDS Console
2. Click "Create Database"
3. Engine: MySQL 8.0
4. DB instance identifier: student-result-db
5. Master username: admin
6. Master password: (strong password)
7. Instance class: db.t3.small
8. Storage: 20 GB
9. Create security group for RDS

#### Step 3: Configure EC2 Instance

```bash
# SSH into instance
ssh -i your-key.pem ubuntu@your-instance-ip

# Update system
sudo apt-get update
sudo apt-get upgrade -y

# Install Docker
sudo apt-get install -y docker.io docker-compose git

# Add user to docker group
sudo usermod -aG docker $USER
newgrp docker

# Clone repository
git clone <repo-url>
cd student-result-system

# Create .env file
cat > .env << EOF
FLASK_ENV=production
DATABASE_URL=mysql+pymysql://admin:password@your-rds-endpoint:3306/student_result_db
SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')
EOF

# Build and start
docker-compose up -d
```

#### Step 4: Setup Nginx with SSL

```bash
# Install Certbot
sudo apt-get install -y certbot python3-certbot-nginx

# Get SSL certificate
sudo certbot certonly --nginx -d your-domain.com

# Update nginx.conf with SSL config
# Restart nginx
docker-compose restart nginx
```

### Option 2: ECS (Elastic Container Service)

```bash
# 1. Push image to ECR
aws ecr create-repository --repository-name student-result-system
aws ecr get-login-password --region us-east-1 | \
  docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

docker tag student-result-system <account-id>.dkr.ecr.us-east-1.amazonaws.com/student-result-system:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/student-result-system:latest

# 2. Create ECS task definition
# 3. Create ECS service with load balancer
# 4. Configure RDS security group
```

---

## Google Cloud Deployment

### Option 1: Cloud Run

```bash
# 1. Authenticate
gcloud auth login
gcloud config set project your-project-id

# 2. Build image
gcloud builds submit --tag gcr.io/your-project-id/student-result-system

# 3. Create Cloud SQL instance
gcloud sql instances create student-result-db \
  --database-version=MYSQL_8_0 \
  --tier=db-f1-micro \
  --region=us-central1

# 4. Create database
gcloud sql databases create student_result_db \
  --instance=student-result-db

# 5. Deploy to Cloud Run
gcloud run deploy student-result-system \
  --image gcr.io/your-project-id/student-result-system \
  --platform managed \
  --region us-central1 \
  --memory 512Mi \
  --cpu 1 \
  --set-env-vars="FLASK_ENV=production,DATABASE_URL=mysql+pymysql://root:password@/student_result_db?unix_socket=/cloudsql/project:region:student-result-db,SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')" \
  --add-cloudsql-instances project:region:student-result-db
```

### Option 2: Compute Engine

```bash
# 1. Create VM instance
gcloud compute instances create student-result-app \
  --image-family=ubuntu-2204-lts \
  --image-project=ubuntu-os-cloud \
  --machine-type=e2-medium \
  --zone=us-central1-a

# 2. SSH and setup
gcloud compute ssh student-result-app --zone=us-central1-a

# 3. Follow EC2 setup instructions
```

---

## Heroku Deployment

```bash
# 1. Install Heroku CLI
# Visit: https://devcenter.heroku.com/articles/heroku-cli

# 2. Login
heroku login

# 3. Create app
heroku create your-app-name

# 4. Add MySQL add-on
heroku addons:create cleardb:ignite

# 5. Set environment variables
heroku config:set \
  FLASK_ENV=production \
  SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')

# 6. Deploy
git push heroku main

# 7. View logs
heroku logs --tail
```

Create `Procfile`:
```
web: gunicorn app:app
```

---

## DigitalOcean Deployment

```bash
# 1. Create Droplet (Ubuntu 22.04, 2GB RAM)

# 2. SSH and setup
ssh root@your-droplet-ip

# 3. Install Docker
apt-get update
apt-get install -y docker.io docker-compose git

# 4. Clone and deploy
git clone <repo-url>
cd student-result-system
docker-compose up -d

# 5. Setup reverse proxy with Let's Encrypt
apt-get install -y certbot python3-certbot-nginx nginx
certbot certonly --standalone -d your-domain.com
```

---

## Production Checklist

### Security

- [ ] Change default admin credentials
- [ ] Generate strong SECRET_KEY: `python -c 'import secrets; print(secrets.token_hex(32))'`
- [ ] Enable HTTPS with SSL certificate
- [ ] Configure CORS if needed
- [ ] Enable database backups
- [ ] Set up firewall rules
- [ ] Use environment variables for secrets
- [ ] Enable CloudTrail/audit logging
- [ ] Review security headers in nginx.conf

### Database

- [ ] Create automated backups
- [ ] Enable encryption at rest
- [ ] Use strong database passwords
- [ ] Create read replicas for high availability
- [ ] Setup monitoring and alerts
- [ ] Regular integrity checks
- [ ] Document backup recovery procedures

### Monitoring & Logging

- [ ] Setup CloudWatch/Stackdriver monitoring
- [ ] Configure application logging
- [ ] Setup error tracking (Sentry)
- [ ] Monitor database performance
- [ ] Setup uptime monitoring
- [ ] Create dashboards
- [ ] Configure alerts

### Performance

- [ ] Enable caching headers
- [ ] Setup CDN for static files
- [ ] Configure database connection pooling
- [ ] Setup load balancer
- [ ] Enable auto-scaling
- [ ] Optimize database queries
- [ ] Monitor response times

### Deployment

- [ ] Use version control
- [ ] Setup CI/CD pipeline
- [ ] Automated testing
- [ ] Blue-green deployment
- [ ] Health checks
- [ ] Graceful shutdown handling
- [ ] Database migration strategy

### Backup & Recovery

- [ ] Daily automated backups
- [ ] Test backup restoration
- [ ] Document recovery procedures
- [ ] Store backups in multiple regions
- [ ] Versioning of important data

---

## Scaling Strategies

### Horizontal Scaling
```yaml
# Scale with multiple application instances
services:
  web:
    deploy:
      replicas: 3  # Multiple instances
```

### Database Optimization
- Add read replicas
- Enable query caching
- Index frequently used columns
- Archive old data

### Caching
- Redis for session storage
- HTTP caching headers
- Database query caching

---

## Monitoring Examples

### CloudWatch (AWS)
```bash
aws cloudwatch put-metric-alarm \
  --alarm-name high-cpu \
  --alarm-description "Alert when CPU is high" \
  --metric-name CPUUtilization \
  --namespace AWS/RDS \
  --statistic Average \
  --period 300 \
  --threshold 80 \
  --comparison-operator GreaterThanThreshold
```

### Stackdriver (Google Cloud)
```bash
gcloud monitoring policies create \
  --notification-channels=CHANNEL_ID \
  --display-name="CPU Utilization Alert"
```

---

## Troubleshooting Deployment

### Database Connection Fails
```bash
# Test connection
mysql -h instance-endpoint -u admin -p database_name

# Check security groups
# Verify database is running
# Check environment variables
echo $DATABASE_URL
```

### Application Won't Start
```bash
# Check logs
docker-compose logs web

# Verify requirements
pip list

# Test database
python -c "from app import db; db.create_all()"
```

### Out of Memory
```bash
# Increase container memory in docker-compose.yml
# Or upgrade instance type in cloud console

# Monitor memory usage
docker stats
```

---

## Support & Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Docker Documentation](https://docs.docker.com/)
- [AWS RDS Documentation](https://docs.aws.amazon.com/rds/)
- [Google Cloud SQL Documentation](https://cloud.google.com/sql/docs)
- [Heroku Documentation](https://devcenter.heroku.com/)

---

**Last Updated**: 2024 | Version 1.0
