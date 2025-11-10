# BlueCollar - Blue-Collar Worker Platform

A Django-based platform connecting customers with trusted blue-collar workers.

## Features

- **User Management**: Customer, Worker, and Admin roles
- **Service Categories**: Plumbing, Electrical, Carpentry, HVAC, etc.
- **Worker Profiles**: Ratings, trust scores, verification status
- **Elegant UI**: Modern design with gradients and animations
- **Indian Pricing**: All prices in Indian Rupees (₹)

## Quick Start

### Option 1: Automatic Setup (Recommended)
**Windows:**
```bash
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

**Python Script:**
```bash
python run.py
```

### Option 2: Manual Setup
1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Setup Database**:
   ```bash
   python manage.py migrate
   ```

3. **Create Admin User**:
   ```bash
   python manage.py createsuperuser
   ```

4. **Run Server**:
   ```bash
   python manage.py runserver 127.0.0.1:8001
   ```

5. **Access Application**:
   - Homepage: http://127.0.0.1:8001/
   - Admin Panel: http://127.0.0.1:8001/admin/

## Login Credentials

- **Admin**: Use the superuser credentials you created
- **Demo Users**: Register new accounts through the app

## File Structure

All files are in a single folder for easy deployment:

- `manage.py` - Django management script
- `settings.py` - Django settings
- `urls.py` - URL configuration
- `models.py` - Database models
- `views.py` - View functions
- `admin.py` - Admin configuration
- `forms.py` - Form definitions
- `templates/` - HTML templates
- `requirements.txt` - Python dependencies

## Technology Stack

- **Backend**: Django 5.0.6
- **Frontend**: Bootstrap 5, Font Awesome
- **Database**: SQLite (default)
- **Styling**: CSS3 with gradients and animations

## License

MIT License
