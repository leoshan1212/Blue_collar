from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Count, Avg
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


def api_root(request):
    """API root endpoint"""
    return JsonResponse({
        'message': 'Welcome to BlueCollar API',
        'version': '1.0.0',
        'endpoints': {
            'health': '/api/health/',
            'accounts': '/api/accounts/',
            'services': '/api/services/',
            'bookings': '/api/bookings/',
            'admin': '/admin/',
        }
    })


def health_check(request):
    """Health check endpoint"""
    return JsonResponse({
        'status': 'healthy',
        'message': 'BlueCollar API is running',
        'version': '1.0.0'
    })


def home_view(request):
    """Homepage view"""
    # Sample categories for demo
    categories = [
        {'name': 'Plumbing', 'icon': '🔧', 'description': 'Professional plumbing services', 'slug': 'plumbing', 'is_emergency_available': True},
        {'name': 'Electrical', 'icon': '⚡', 'description': 'Licensed electrical work', 'slug': 'electrical', 'is_emergency_available': True},
        {'name': 'Carpentry', 'icon': '🔨', 'description': 'Custom woodwork services', 'slug': 'carpentry', 'is_emergency_available': False},
        {'name': 'HVAC', 'icon': '❄️', 'description': 'Heating and cooling services', 'slug': 'hvac', 'is_emergency_available': True},
        {'name': 'Painting', 'icon': '🎨', 'description': 'Interior and exterior painting', 'slug': 'painting', 'is_emergency_available': False},
        {'name': 'Cleaning', 'icon': '🧹', 'description': 'Professional cleaning services', 'slug': 'cleaning', 'is_emergency_available': False},
    ]

    # Sample featured workers
    featured_workers = [
        {'user': {'first_name': 'John', 'last_name': 'Smith'}, 'business_name': 'Smith Plumbing', 'average_rating': 4.8, 'total_reviews': 45, 'trust_score': 95, 'hourly_rate': 1500},
        {'user': {'first_name': 'Sarah', 'last_name': 'Johnson'}, 'business_name': 'Johnson Electric', 'average_rating': 4.9, 'total_reviews': 38, 'trust_score': 98, 'hourly_rate': 1800},
        {'user': {'first_name': 'Mike', 'last_name': 'Wilson'}, 'business_name': 'Wilson Woodworks', 'average_rating': 4.7, 'total_reviews': 52, 'trust_score': 92, 'hourly_rate': 1200},
    ]

    context = {
        'categories': categories,
        'featured_workers': featured_workers,
    }
    return render(request, 'home.html', context)


def about_view(request):
    """About page view"""
    stats = {
        'total_workers': 150,
        'total_services': 45,
        'total_categories': 8,
        'completed_jobs': 1250,
    }
    return render(request, 'about.html', {'stats': stats})


def services_view(request):
    """Services listing view"""
    # Sample services data
    categories = [
        {
            'name': 'Plumbing', 'icon': '🔧', 'description': 'Professional plumbing services', 'slug': 'plumbing', 'is_emergency_available': True,
            'services': [
                {'name': 'Leak Repair', 'description': 'Fix leaking pipes and faucets', 'base_price': 1500, 'is_emergency_service': True, 'id': 1},
                {'name': 'Drain Cleaning', 'description': 'Clear blocked drains', 'base_price': 2000, 'is_emergency_service': True, 'id': 2},
                {'name': 'Toilet Installation', 'description': 'Install new toilets', 'base_price': 3000, 'is_emergency_service': False, 'id': 3},
            ]
        },
        {
            'name': 'Electrical', 'icon': '⚡', 'description': 'Licensed electrical work', 'slug': 'electrical', 'is_emergency_available': True,
            'services': [
                {'name': 'Outlet Installation', 'description': 'Install electrical outlets', 'base_price': 1600, 'is_emergency_service': False, 'id': 4},
                {'name': 'Circuit Breaker Repair', 'description': 'Fix electrical panel issues', 'base_price': 2400, 'is_emergency_service': True, 'id': 5},
                {'name': 'Light Fixture Installation', 'description': 'Install ceiling and wall lights', 'base_price': 1800, 'is_emergency_service': False, 'id': 6},
            ]
        },
        {
            'name': 'Carpentry', 'icon': '🔨', 'description': 'Custom woodwork services', 'slug': 'carpentry', 'is_emergency_available': False,
            'services': [
                {'name': 'Cabinet Installation', 'description': 'Install kitchen and bathroom cabinets', 'base_price': 4000, 'is_emergency_service': False, 'id': 7},
                {'name': 'Furniture Assembly', 'description': 'Assemble furniture and fixtures', 'base_price': 1200, 'is_emergency_service': False, 'id': 8},
            ]
        }
    ]
    return render(request, 'services.html', {'categories': categories})


def category_services_view(request, category_slug):
    """Category-specific services view"""
    category = get_object_or_404(ServiceCategory, slug=category_slug)
    services = Service.objects.filter(category=category)
    return render(request, 'category_services.html', {
        'category': category,
        'services': services
    })


def service_workers_view(request, service_id):
    """Workers for a specific service"""
    service = get_object_or_404(Service, id=service_id)
    worker_services = WorkerService.objects.filter(
        service=service,
        is_available=True,
        worker__is_available=True
    ).select_related('worker__user')
    
    return render(request, 'service_workers.html', {
        'service': service,
        'worker_services': worker_services
    })


def login_view(request):
    """Login view"""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, 'Username and password are required.')
        else:
            from django.contrib.auth import authenticate
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name or user.username}!')
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html', {})


def register_view(request):
    """Registration view"""
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        email = request.POST.get('email', '')
        first_name = request.POST.get('first_name', '')
        last_name = request.POST.get('last_name', '')
        role = request.POST.get('role', 'customer')

        # Basic validation
        if not username or not password1 or not password2:
            messages.error(request, 'Username and passwords are required.')
        elif password1 != password2:
            messages.error(request, 'Passwords do not match.')
        elif User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
        elif len(password1) < 8:
            messages.error(request, 'Password must be at least 8 characters long.')
        else:
            try:
                # Create user
                user = User.objects.create_user(
                    username=username,
                    password=password1,
                    email=email,
                    first_name=first_name,
                    last_name=last_name
                )
                login(request, user)
                messages.success(request, f'Welcome to BlueCollar, {user.first_name or user.username}!')
                return redirect('dashboard')
            except Exception as e:
                messages.error(request, f'Error creating account: {str(e)}')

    return render(request, 'register.html', {})


def logout_view(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('home')


@login_required
def dashboard_view(request):
    """Dashboard view"""
    user = request.user
    context = {'user': user}

    # Simple role detection based on user properties
    if user.is_superuser:
        user_role = 'admin'
    elif user.username.endswith('_plumber') or user.username.endswith('_electrician') or user.username.endswith('_carpenter'):
        user_role = 'worker'
    else:
        user_role = 'customer'

    # Create a simple user profile object for template
    user_profile = type('UserProfile', (), {
        'role': user_role,
        'get_role_display': lambda: user_role.title()
    })()

    context['user_profile'] = user_profile

    if user_role == 'admin':
        # Admin dashboard
        context.update({
            'total_users': User.objects.count(),
            'total_workers': 25,
            'total_services': 45,
            'total_categories': 8,
        })
    elif user_role == 'worker':
        # Worker dashboard - sample data
        worker_profile = type('WorkerProfile', (), {
            'average_rating': 4.8,
            'trust_score': 95,
            'total_jobs_completed': 45,
            'hourly_rate': 1500,
            'is_background_checked': True,
            'is_license_verified': True,
            'is_insurance_verified': True,
            'is_available': True,
            'is_emergency_available': False,
        })()
        context.update({
            'worker_profile': worker_profile,
            'total_bookings': 12,
            'completed_jobs': 45,
            'pending_bookings': 3,
        })
    else:
        # Customer dashboard
        context.update({
            'total_bookings': 5,
            'completed_bookings': 3,
            'pending_bookings': 2,
        })

    return render(request, 'dashboard.html', context)


def category_services_view(request, category_slug):
    """Category-specific services view"""
    # Sample data for demo
    category = {'name': category_slug.title(), 'slug': category_slug, 'description': f'{category_slug.title()} services'}
    services = [
        {'name': f'{category_slug.title()} Service 1', 'description': 'Professional service', 'base_price': 1500, 'id': 1},
        {'name': f'{category_slug.title()} Service 2', 'description': 'Expert service', 'base_price': 2000, 'id': 2},
    ]
    return render(request, 'category_services.html', {'category': category, 'services': services})


def service_workers_view(request, service_id):
    """Workers for a specific service"""
    # Sample data for demo
    service = {'name': 'Sample Service', 'description': 'Professional service', 'base_price': 1500, 'price_unit': 'per hour'}
    worker_services = [
        {'worker': {'user': {'first_name': 'John', 'last_name': 'Smith'}}, 'effective_price': 1500},
        {'worker': {'user': {'first_name': 'Sarah', 'last_name': 'Johnson'}}, 'effective_price': 1800},
    ]
    return render(request, 'service_workers.html', {'service': service, 'worker_services': worker_services})
