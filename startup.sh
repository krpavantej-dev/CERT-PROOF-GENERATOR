#!/bin/bash
# Startup script for Azure App Service
# This file tells Azure how to run your Flask app

# Install dependencies if needed
pip install -r requirements.txt

# Run the app with gunicorn
gunicorn --bind=0.0.0.0:8000 --timeout 600 --workers 2 --threads 4 app:app

