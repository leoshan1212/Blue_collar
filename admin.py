from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import UserProfile, ServiceCategory, Service, WorkerProfile, WorkerService, Booking, Review


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'role', 'phone_number', 'city', 'is_verified', 'created_at']
    list_filter = ['role', 'is_verified', 'created_at']
    search_fields = ['user__username', 'user__email', 'user__first_name', 'user__last_name']


@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon', 'is_emergency_available', 'created_at']
    list_filter = ['is_emergency_available', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'base_price', 'price_unit', 'is_emergency_service']
    list_filter = ['category', 'is_emergency_service', 'created_at']
    search_fields = ['name', 'description']


@admin.register(WorkerProfile)
class WorkerProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'business_name', 'hourly_rate', 'years_of_experience', 'average_rating', 'trust_score', 'is_available']
    list_filter = ['is_available', 'is_emergency_available', 'is_background_checked', 'is_license_verified']
    search_fields = ['user__username', 'user__first_name', 'user__last_name', 'business_name']


@admin.register(WorkerService)
class WorkerServiceAdmin(admin.ModelAdmin):
    list_display = ['worker', 'service', 'effective_price', 'is_available', 'is_emergency_available']
    list_filter = ['service__category', 'is_available', 'is_emergency_available']
    search_fields = ['worker__user__username', 'worker__user__first_name', 'worker__user__last_name', 'service__name']

    def effective_price(self, obj):
        return f"₹{obj.effective_price}"
    effective_price.short_description = 'Price'


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['id', 'customer', 'worker', 'service', 'status', 'scheduled_date', 'total_price', 'is_emergency']
    list_filter = ['status', 'is_emergency', 'created_at']
    search_fields = ['customer__username', 'worker__user__username', 'service__name']
    date_hierarchy = 'scheduled_date'


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['booking', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['booking__customer__username', 'booking__worker__user__username', 'comment']
