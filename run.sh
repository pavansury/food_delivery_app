#!/bin/bash

# Food Delivery App Startup Script

echo "Starting Food Delivery App..."

# Set environment variables
export FLASK_APP=run.py
export FLASK_ENV=development
export FLASK_DEBUG=1

# Create instance directory if it doesn't exist
mkdir -p instance

# Create uploads directory if it doesn't exist
mkdir -p static/uploads/restaurants
mkdir -p static/uploads/menu_items

# Install dependencies if requirements.txt exists and virtual environment is not active
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Starting Flask application..."
python run.py