@echo off
:: Quick setup script for SATGE-1 Django on Windows

echo.
echo ========================================
echo SATGE-1 Django LMS - Quick Setup
echo ========================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.9+
    pause
    exit /b 1
)

:: Create virtual environment
echo Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

:: Activate virtual environment
call venv\Scripts\activate.bat

:: Install dependencies
echo Installing dependencies...
pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

:: Configure .env
if not exist .env (
    echo Creating .env from template...
    copy .env.example .env
    echo Please edit .env with your database credentials
)

:: Run migrations
echo Running migrations...
python manage.py migrate
if errorlevel 1 (
    echo ERROR: Migration failed
    pause
    exit /b 1
)

:: Create demo data
echo Creating demo data...
python manage.py init_lms --demo
if errorlevel 1 (
    echo WARNING: Demo data creation had issues
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the server, run:
echo   venv\Scripts\activate
echo   python manage.py runserver
echo.
echo Then visit: http://localhost:8000
echo.
echo Demo Credentials:
echo   Staff: teacher@lms.com / password123
echo   Student: student@lms.com / password123
echo.
pause
