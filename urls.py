"""
URL configuration for BlueCollar project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
import views

# Customize admin site
admin.site.site_header = getattr(settings, 'ADMIN_SITE_HEADER', 'BlueCollar Administration')
admin.site.site_title = getattr(settings, 'ADMIN_SITE_TITLE', 'BlueCollar Admin')
admin.site.index_title = getattr(settings, 'ADMIN_INDEX_TITLE', 'Welcome to BlueCollar Administration')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', views.api_root, name='api_root'),
    path('api/health/', views.health_check, name='health_check'),
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('services/', views.services_view, name='services'),
    path('services/<slug:category_slug>/', views.category_services_view, name='category_services'),
    path('service/<int:service_id>/workers/', views.service_workers_view, name='service_workers'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
