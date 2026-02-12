from django.urls import path
from . import views

urlpatterns = [

    # ========================
    # CUSTOMER ROUTES
    # ========================

    path('', views.package_list, name='package_list'),
    path('appointments/', views.appointment_dashboard, name='appointment_dashboard'),
    path('appointments/create/<int:package_id>/', views.book_appointment, name='appointment_create'),
    path('appointments/<int:pk>/', views.appointment_detail, name='appointment_detail'),
    path('appointments/<int:pk>/cancel/', views.cancel_appointment, name='appointment_cancel'),

    # ========================
    # ADMIN ROUTES
    # ========================

    path('admin/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    
    path('admin/packages/', views.admin_package_list, name='admin_package_list'),
    path('admin/packages/create/', views.admin_package_create, name='admin_package_create'),
    path('admin/packages/<int:pk>/edit/', views.admin_package_edit, name='admin_package_edit'),
    path('admin/packages/<int:pk>/toggle/', views.admin_package_toggle, name='admin_package_toggle'),

    path('admin/appointments/', views.admin_appointment_list, name='admin_appointment_list'),
    path('admin/appointments/<int:pk>/', views.admin_appointment_detail, name='admin_appointment_detail'),
    path('admin/appointments/<int:pk>/status/<str:status>/', views.admin_appointment_status, name='admin_appointment_status'),

    path('admin/archived/', views.admin_archived_list, name='admin_archived_list'),
]
