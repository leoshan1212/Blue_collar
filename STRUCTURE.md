# BlueCollar App - Single Folder Structure

## 📁 File Organization

```
bluecollar_app/
├── 🐍 Python Files
│   ├── manage.py              # Django management script
│   ├── settings.py            # Django settings
│   ├── urls.py               # URL configuration
│   ├── wsgi.py               # WSGI configuration
│   ├── __init__.py           # Python package marker
│   ├── models.py             # Database models
│   ├── views.py              # View functions
│   ├── admin.py              # Admin configuration
│   ├── forms.py              # Form definitions
│   └── apps.py               # App configuration
│
├── 🎨 Templates
│   ├── templates/
│   │   ├── base.html         # Base template with elegant styling
│   │   ├── home.html         # Homepage
│   │   ├── login.html        # Login page
│   │   ├── register.html     # Registration page
│   │   ├── dashboard.html    # User dashboard
│   │   ├── services.html     # Services listing
│   │   └── about.html        # About page
│
├── 🔧 Management Commands
│   ├── management/
│   │   ├── __init__.py
│   │   └── commands/
│   │       ├── __init__.py
│   │       └── create_sample_data.py  # Sample data creation
│
├── 🚀 Startup Scripts
│   ├── run.py                # Python startup script
│   ├── start.bat             # Windows batch file
│   └── start.sh              # Linux/Mac shell script
│
└── 📄 Documentation
    ├── requirements.txt      # Python dependencies
    ├── README.md            # Main documentation
    └── STRUCTURE.md         # This file
```

## 🎯 Key Features

### 🎨 **Elegant Design**
- Modern gradient color scheme
- Glassmorphism effects
- Smooth animations
- Responsive layout

### 🔐 **User Management**
- Customer, Worker, Admin roles
- Authentication system
- Profile management
- Dashboard for each role

### 🛠️ **Service Management**
- Multiple service categories
- Worker profiles with ratings
- Trust score system
- Emergency services

### 💰 **Indian Market Ready**
- Pricing in Indian Rupees (₹)
- Localized content
- Competitive pricing structure

## 🚀 Quick Start

### Option 1: Python Script
```bash
python run.py
```

### Option 2: Batch File (Windows)
```bash
start.bat
```

### Option 3: Shell Script (Linux/Mac)
```bash
chmod +x start.sh
./start.sh
```

### Option 4: Manual Steps
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py create_sample_data
python manage.py runserver 127.0.0.1:8001
```

## 🔑 Login Credentials

- **Admin**: admin / admin123
- **Worker**: john_plumber / worker123  
- **Customer**: customer1 / customer123

## 🌐 Access Points

- **Homepage**: http://127.0.0.1:8001/
- **Admin Panel**: http://127.0.0.1:8001/admin/
- **Services**: http://127.0.0.1:8001/services/
- **About**: http://127.0.0.1:8001/about/

## 📱 Features

✅ **User Registration & Login**
✅ **Role-based Dashboards**  
✅ **Service Categories & Listings**
✅ **Worker Profiles with Ratings**
✅ **Admin Panel**
✅ **Responsive Design**
✅ **Elegant UI with Animations**
✅ **Indian Rupee Pricing**
✅ **Sample Data Included**

## 🛠️ Technology Stack

- **Backend**: Django 5.0.6
- **Frontend**: Bootstrap 5 + Custom CSS
- **Database**: SQLite (default)
- **Icons**: Font Awesome 6
- **Fonts**: Google Fonts (Inter)

## 📦 Dependencies

- Django==5.0.6
- Pillow==10.3.0

## 🎨 Color Scheme

- **Primary**: Elegant Indigo (#667eea)
- **Secondary**: Teal (#38b2ac)  
- **Accent**: Amber (#ed8936)
- **Gradients**: Multi-color elegant gradients
- **Effects**: Glassmorphism, shadows, animations

This single-folder structure makes it easy to deploy, share, and run the BlueCollar application!
