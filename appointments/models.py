# appointments/models.py
"""
Models for Banelo Appointment System
- Service: Pastries and beverages offered
- Appointment: Customer bookings
"""
from django.db import models
from django.contrib.auth.models import User


class Service(models.Model):
    """
    Services offered by Banelo (pastries & beverages)
    """
    SERVICE_TYPES = [
        ('pastry', 'Pastry'),
        ('beverage', 'Beverage'),
    ]
    
    name = models.CharField(max_length=200)
    description = models.TextField()
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    duration = models.PositiveIntegerField(default=30, help_text="Duration in minutes")  # ADD THIS LINE
    is_available = models.BooleanField(default=True)
    image_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.name} - {self.get_service_type_display()}"
    
    class Meta:
        ordering = ['service_type', 'name']


class Package(models.Model):
    name = models.CharField(max_length=200)
    pax = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.pax} pax)"


class Appointment(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('archived', 'Archived'),
    ]

    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    package = models.ForeignKey(Package, on_delete=models.SET_NULL, null=True)

    event_date = models.DateField()
    event_location = models.CharField(max_length=255)

    # 🔹 Customer special request
    customer_note = models.TextField(
        blank=True,
        null=True,
        help_text="Customer flavor request or special instructions"
    )

    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.username} - {self.package.name}"



        
# Update accounts/models.py to link with User
# Add this to your existing Account model:
"""
# accounts/models.py
from django.contrib.auth.models import User

class Account(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)  # Add this line
    username = models.CharField(max_length=100, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.username

    class Meta:
        ordering = ['-created_at']
"""