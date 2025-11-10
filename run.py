#!/usr/bin/env python
"""
Simple script to run the BlueCollar application
"""
import os
import sys
import subprocess

def main():
    print("🚀 Starting BlueCollar Application...")
    
    # Check if Django is installed
    try:
        import django
        print(f"✅ Django {django.get_version()} found")
    except ImportError:
        print("❌ Django not found. Installing dependencies...")
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
    
    # Set Django settings
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'settings')
    
    # Run migrations
    print("🔧 Running database migrations...")
    subprocess.run([sys.executable, "manage.py", "migrate"])
    
    # Create sample data
    print("📊 Creating sample data...")
    subprocess.run([sys.executable, "manage.py", "create_sample_data"])
    
    # Start server
    print("🌐 Starting development server...")
    print("📱 Access your app at: http://127.0.0.1:8001/")
    print("🔧 Admin panel at: http://127.0.0.1:8001/admin/")
    print("🔑 Login with: admin / admin123")
    print("\n" + "="*50)
    
    subprocess.run([sys.executable, "manage.py", "runserver", "127.0.0.1:8001"])

if __name__ == "__main__":
    main()
