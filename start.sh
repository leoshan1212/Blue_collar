#!/bin/bash
echo "🚀 Starting BlueCollar Application..."
echo

echo "📦 Installing dependencies..."
pip install -r requirements.txt

echo
echo "🔧 Setting up database..."
python manage.py migrate

echo
echo "📊 Creating sample data..."
python manage.py create_sample_data

echo
echo "🌐 Starting server..."
echo "📱 Access your app at: http://127.0.0.1:8001/"
echo "🔧 Admin panel at: http://127.0.0.1:8001/admin/"
echo "🔑 Login with: admin / admin123"
echo
echo "================================================"
python manage.py runserver 127.0.0.1:8001
