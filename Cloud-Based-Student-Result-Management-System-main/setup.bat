@echo off
REM Student Result Management System - Setup Script for Windows

echo ==================================
echo Student Result Management System
echo Setup Script
echo ==================================
echo.

REM Check Python version
echo Checking Python version...
python --version
echo.

REM Create virtual environment
echo Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo. Virtual environment created
) else (
    echo. Virtual environment already exists
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo. Virtual environment activated
echo.

REM Install dependencies
echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt
echo. Dependencies installed
echo.

REM Create .env file if it doesn't exist
if not exist ".env" (
    echo Creating .env file...
    copy .env.example .env
    echo. .env file created
    echo NOTE: Please edit .env with your database credentials
) else (
    echo. .env file already exists
)
echo.

echo ==================================
echo Setup Complete!
echo ==================================
echo.
echo Next steps:
echo 1. Edit .env file with your database credentials
echo 2. Create your database:
echo    mysql -u root -p
echo    CREATE DATABASE student_result_db;
echo.
echo 3. Run the application:
echo    python app.py
echo.
echo 4. Open browser: http://localhost:5000
echo    Default admin: admin@example.com / admin123
echo.

pause
