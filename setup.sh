#!/bin/bash
# Quick setup script for SATGE-1 Django on Linux/Mac

echo ""
echo "========================================"
echo "SATGE-1 Django LMS - Quick Setup"
echo "========================================"
echo ""

# Check Python
python3 --version >/dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "ERROR: Python 3 not found. Please install Python 3.9+"
    exit 1
fi

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to create virtual environment"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt --quiet
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi

# Configure .env
if [ ! -f .env ]; then
    echo "Creating .env from template..."
    cp .env.example .env
    echo "Please edit .env with your database credentials"
fi

# Run migrations
echo "Running migrations..."
python manage.py migrate
if [ $? -ne 0 ]; then
    echo "ERROR: Migration failed"
    exit 1
fi

# Create demo data
echo "Creating demo data..."
python manage.py init_lms --demo

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "To start the server, run:"
echo "  source venv/bin/activate"
echo "  python manage.py runserver"
echo ""
echo "Then visit: http://localhost:8000"
echo ""
echo "Demo Credentials:"
echo "  Staff: teacher@lms.com / password123"
echo "  Student: student@lms.com / password123"
echo ""
