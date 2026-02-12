# accounts/views.py
"""
Clean views - Templates handle atomic design via includes
ADMIN-ONLY ACCESS
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import AccountForm


# Check if user is admin
def is_admin(user):
    return user.is_staff or user.is_superuser


@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def account_list(request):
    """
    List all accounts - ADMIN ONLY
    """
    accounts = User.objects.all()
    
    context = {
        'accounts': accounts,
        'title': '👥 Account Management',
        'active': 'accounts',
        'show_nav': True
    }
    
    return render(request, 'accounts/account_list.html', context)


@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def account_create(request):
    """
    Create account - ADMIN ONLY
    """
    if request.method == 'POST':
        form = AccountForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully!')
            return redirect('account_list')
    else:
        form = AccountForm()
    
    context = {
        'form': form,
        'action': 'Create'
    }
    
    return render(request, 'accounts/account_form.html', context)


@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def account_update(request, pk):
    """
    Update account - ADMIN ONLY
    """
    account = get_object_or_404(User, pk=pk)
    
    if request.method == 'POST':
        form = AccountForm(request.POST, instance=account)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account updated successfully!')
            return redirect('account_list')
    else:
        form = AccountForm(instance=account)
    
    context = {
        'form': form,
        'action': 'Update'
    }
    
    return render(request, 'accounts/account_form.html', context)


@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def account_delete(request, pk):
    """
    Delete account with confirmation - ADMIN ONLY
    """
    account = get_object_or_404(User, pk=pk)
    
    if request.method == 'POST':
        account.delete()
        messages.success(request, 'Account deleted successfully!')
        return redirect('account_list')
    
    context = {
        'account': account
    }
    
    return render(request, 'accounts/account_confirm_delete.html', context)