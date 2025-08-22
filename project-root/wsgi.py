#!/usr/bin/env python3
"""
WSGI entry point for Render deployment
This file serves as the entry point for gunicorn to avoid ModuleNotFoundError
"""

import os
import sys

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(__file__))

# Import the Flask app
from app import app

# This is needed for gunicorn to find the app
application = app

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 10000)))
