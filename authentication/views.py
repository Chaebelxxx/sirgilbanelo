# authentication/views.py
"""
Views for user authentication
"""
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm, UserLoginForm
from django.urls import reverse


def home(request):
    if request.user.is_authenticated:
        if request.user.is_staff or request.user.is_superuser:
            return redirect('account_list')
        return redirect('appointment_dashboard')

    features = [
        {
            "title": "📅 Easy Booking",
            "description": "Schedule your appointments with just a few clicks",
        },
        {
            "title": "⏰ Time Management",
            "description": "Never miss an appointment with our reminder system",
        },
        {
            "title": "👥 Account Management",
            "description": "Manage your profile and booking history effortlessly",
        },
    ]

    return render(request, "authentication/home.html", {
        "features": features,
        "login_url": reverse("login"),
        "register_url": reverse("register"),
    })

def register(request):
    """
    User registration view
    """
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        email = request.POST.get('email')

        from django.contrib.auth.models import User
        if User.objects.filter(email=email).exists():
            messages.error(request, 'That email is already in use. Please use a different email address.')
            return render(request, 'authentication/register.html', {'form': form})

        if form.is_valid():
            user = form.save()
            user.email = email
            login(request, user)
            messages.success(request, 'Registration successful! Welcome to Banelo.')
            return redirect('appointment_dashboard')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'authentication/register.html', {'form': form})


def user_login(request):
    """
    User login view
    """
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {user.first_name}!')
                
                # Redirect based on user type
                if user.is_staff or user.is_superuser:
                    return redirect('account_list')
                return redirect('appointment_dashboard')
    else:
        form = UserLoginForm()
    
    return render(request, 'authentication/login.html', {'form': form})


@login_required
def user_logout(request):
    """
    User logout view
    """
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')

