from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from ...models import UserProfile, ServiceCategory, Service, WorkerProfile, WorkerService
import random


class Command(BaseCommand):
    help = 'Create sample data for BlueCollar application'

    def handle(self, *args, **options):
        self.stdout.write('Creating sample data...')

        # Create admin user
        admin_user, created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@bluecollar.com',
                'first_name': 'Admin',
                'last_name': 'User',
                'is_staff': True,
                'is_superuser': True,
            }
        )
        if created:
            admin_user.set_password('admin123')
            admin_user.save()
            # Create admin profile
            UserProfile.objects.create(
                user=admin_user,
                role='admin'
            )
            self.stdout.write(f'Created admin user: {admin_user.username}')

        # Create service categories
        categories_data = [
            {
                'name': 'Plumbing',
                'description': 'Professional plumbing services for homes and businesses',
                'icon': '🔧',
                'is_emergency_available': True
            },
            {
                'name': 'Electrical',
                'description': 'Licensed electrical work and repairs',
                'icon': '⚡',
                'is_emergency_available': True
            },
            {
                'name': 'Carpentry',
                'description': 'Custom woodwork and furniture services',
                'icon': '🔨',
                'is_emergency_available': False
            },
            {
                'name': 'HVAC',
                'description': 'Heating, ventilation, and air conditioning services',
                'icon': '❄️',
                'is_emergency_available': True
            },
            {
                'name': 'Painting',
                'description': 'Interior and exterior painting services',
                'icon': '🎨',
                'is_emergency_available': False
            },
            {
                'name': 'Cleaning',
                'description': 'Professional cleaning services',
                'icon': '🧹',
                'is_emergency_available': False
            },
            {
                'name': 'Landscaping',
                'description': 'Garden and outdoor maintenance',
                'icon': '🌿',
                'is_emergency_available': False
            },
            {
                'name': 'Appliance Repair',
                'description': 'Repair services for home appliances',
                'icon': '🔧',
                'is_emergency_available': True
            }
        ]

        categories = {}
        for cat_data in categories_data:
            category, created = ServiceCategory.objects.get_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            categories[cat_data['name']] = category
            if created:
                self.stdout.write(f'Created category: {category.name}')

        # Create services
        services_data = [
            # Plumbing
            {'category': 'Plumbing', 'name': 'Leak Repair', 'description': 'Fix leaking pipes and faucets', 'base_price': 1500.00, 'is_emergency_service': True},
            {'category': 'Plumbing', 'name': 'Drain Cleaning', 'description': 'Clear blocked drains', 'base_price': 2000.00, 'is_emergency_service': True},
            {'category': 'Plumbing', 'name': 'Toilet Installation', 'description': 'Install new toilets', 'base_price': 3000.00, 'is_emergency_service': False},
            
            # Electrical
            {'category': 'Electrical', 'name': 'Outlet Installation', 'description': 'Install electrical outlets', 'base_price': 1600.00, 'is_emergency_service': False},
            {'category': 'Electrical', 'name': 'Circuit Breaker Repair', 'description': 'Fix electrical panel issues', 'base_price': 2400.00, 'is_emergency_service': True},
            {'category': 'Electrical', 'name': 'Light Fixture Installation', 'description': 'Install ceiling and wall lights', 'base_price': 1800.00, 'is_emergency_service': False},
            
            # Carpentry
            {'category': 'Carpentry', 'name': 'Cabinet Installation', 'description': 'Install kitchen and bathroom cabinets', 'base_price': 4000.00, 'is_emergency_service': False},
            {'category': 'Carpentry', 'name': 'Furniture Assembly', 'description': 'Assemble furniture and fixtures', 'base_price': 1200.00, 'is_emergency_service': False},
            
            # HVAC
            {'category': 'HVAC', 'name': 'AC Repair', 'description': 'Air conditioning repair and maintenance', 'base_price': 3000.00, 'is_emergency_service': True},
            {'category': 'HVAC', 'name': 'Heating System Repair', 'description': 'Furnace and heating system repair', 'base_price': 3600.00, 'is_emergency_service': True},
        ]

        for service_data in services_data:
            category = categories[service_data['category']]
            service, created = Service.objects.get_or_create(
                name=service_data['name'],
                category=category,
                defaults={
                    'description': service_data['description'],
                    'base_price': service_data['base_price'],
                    'is_emergency_service': service_data['is_emergency_service']
                }
            )
            if created:
                self.stdout.write(f'Created service: {service.name}')

        # Create worker users and profiles
        workers_data = [
            {
                'username': 'john_plumber',
                'email': 'john@bluecollar.com',
                'phone_number': '+1234567891',
                'first_name': 'John',
                'last_name': 'Smith',
                'city': 'Mumbai',
                'business_name': 'Smith Plumbing Services',
                'hourly_rate': 1500.00,
                'years_of_experience': 8,
                'specializations': 'Leak repair, Drain cleaning, Pipe installation'
            },
            {
                'username': 'sarah_electrician',
                'email': 'sarah@bluecollar.com',
                'phone_number': '+1234567892',
                'first_name': 'Sarah',
                'last_name': 'Johnson',
                'city': 'Delhi',
                'business_name': 'Johnson Electric',
                'hourly_rate': 1800.00,
                'years_of_experience': 12,
                'specializations': 'Residential wiring, Panel upgrades, Smart home installation'
            },
            {
                'username': 'mike_carpenter',
                'email': 'mike@bluecollar.com',
                'phone_number': '+1234567893',
                'first_name': 'Mike',
                'last_name': 'Wilson',
                'city': 'Bangalore',
                'business_name': 'Wilson Woodworks',
                'hourly_rate': 1200.00,
                'years_of_experience': 15,
                'specializations': 'Custom cabinets, Furniture repair, Trim work'
            }
        ]

        for worker_data in workers_data:
            user, created = User.objects.get_or_create(
                username=worker_data['username'],
                defaults={
                    'email': worker_data['email'],
                    'first_name': worker_data['first_name'],
                    'last_name': worker_data['last_name'],
                }
            )
            if created:
                user.set_password('worker123')
                user.save()

                # Create user profile
                UserProfile.objects.create(
                    user=user,
                    role='worker',
                    phone_number=worker_data['phone_number'],
                    city=worker_data['city']
                )

                # Create worker profile
                worker_profile = WorkerProfile.objects.create(
                    user=user,
                    business_name=worker_data['business_name'],
                    hourly_rate=worker_data['hourly_rate'],
                    years_of_experience=worker_data['years_of_experience'],
                    specializations=worker_data['specializations'],
                    is_available=True,
                    is_background_checked=True,
                    is_license_verified=True,
                    is_insurance_verified=True,
                    average_rating=round(random.uniform(4.0, 5.0), 1),
                    total_reviews=random.randint(10, 50),
                    total_jobs_completed=random.randint(20, 100),
                    trust_score=random.randint(85, 100),
                )
                self.stdout.write(f'Created worker: {user.username}')

        # Create customer user
        customer_user, created = User.objects.get_or_create(
            username='customer1',
            defaults={
                'email': 'customer@bluecollar.com',
                'first_name': 'Customer',
                'last_name': 'User',
            }
        )
        if created:
            customer_user.set_password('customer123')
            customer_user.save()
            # Create customer profile
            UserProfile.objects.create(
                user=customer_user,
                role='customer'
            )
            self.stdout.write(f'Created customer user: {customer_user.username}')

        self.stdout.write('Sample data created successfully!')
        self.stdout.write('Login credentials:')
        self.stdout.write('Admin: admin / admin123')
        self.stdout.write('Workers: john_plumber, sarah_electrician, mike_carpenter / worker123')
        self.stdout.write('Customer: customer1 / customer123')
