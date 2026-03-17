#!/bin/bash

# Student Result Management System - Setup Script
# This script automates the setup process for local development

set -e

echo "=================================="
echo "Student Result Management System"
echo "Setup Script"
echo "=================================="
echo ""

# Check Python version
echo "Checking Python version..."
python_version=$(python --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ ! -d "venv" ]; then
    python -m venv venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null || venv\Scripts\activate
echo "✓ Virtual environment activated"
echo ""

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "✓ .env file created"
    echo "NOTE: Please edit .env with your database credentials"
else
    echo "✓ .env file already exists"
fi
echo ""

# Generate SECRET_KEY if not present
if ! grep -q "SECRET_KEY=your-secret-key" .env; then
    echo "SECRET_KEY already configured in .env"
else
    echo "Generating SECRET_KEY..."
    SECRET_KEY=$(python -c 'import secrets; print(secrets.token_hex(32))')
    sed -i.bak "s/SECRET_KEY=your-secret-key-change-in-production/SECRET_KEY=$SECRET_KEY/" .env
    echo "✓ SECRET_KEY generated"
fi
echo ""

echo "=================================="
echo "Setup Complete!"
echo "=================================="
echo ""
echo "Next steps:"
echo "1. Edit .env file with your database credentials"
echo "2. Create your database:"
echo "   mysql -u root -p"
echo "   CREATE DATABASE student_result_db;"
echo ""
echo "3. Run the application:"
echo "   python app.py"
echo ""
echo "4. Open browser: http://localhost:5000"
echo "   Default admin: admin@example.com / admin123"
echo ""
