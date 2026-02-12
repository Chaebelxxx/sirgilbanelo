# appointments/views.py
"""
Views for appointment booking system
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Sum
from .models import Appointment, Package
from .forms import AppointmentForm, PackageForm


# ==============================
# ROLE CHECK
# ==============================

def is_admin(user):
    return user.is_staff or user.is_superuser


# ==============================
# CUSTOMER SIDE
# ==============================

@login_required
def appointment_dashboard(request):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard')

    appointments = Appointment.objects.filter(
        customer=request.user
    ).order_by('-created_at')

    return render(
        request,
        'appointments/appointment_dashboard.html',
        {'appointments': appointments}
    )



@login_required
def book_appointment(request, package_id):
    package = get_object_or_404(Package, pk=package_id, is_active=True)

    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.customer = request.user
            appointment.package = package
            appointment.total_price = package.price
            appointment.save()

            return redirect('appointment_detail', pk=appointment.pk)
    else:
        form = AppointmentForm()

    return render(request, 'appointments/appointment_create.html', {
        'form': form,
        'package': package
    })




@login_required
def appointment_detail(request, pk):
    """
    View appointment details
    """
    appointment = get_object_or_404(
        Appointment,
        pk=pk,
        customer=request.user   # ✅ FIXED
    )

    context = {
        'appointment': appointment
    }

    return render(request, 'appointments/appointment_detail.html', context)



@login_required
def cancel_appointment(request, pk):
    """
    Cancel an appointment (Customer Side)
    """
    appointment = get_object_or_404(
        Appointment,
        pk=pk,
        customer=request.user   # ✅ FIXED
    )

    if request.method == 'POST':
        if appointment.status in ['pending', 'accepted']:
            appointment.status = 'cancelled'
            appointment.save()
            messages.success(request, 'Appointment cancelled successfully.')
        else:
            messages.error(request, 'Cannot cancel this appointment.')

        return redirect('appointment_dashboard')

    context = {
        'appointment': appointment
    }

    return render(request, 'appointments/appointment_cancel_confirm.html', context)



# ==============================
# ADMIN SIDE
# ==============================

@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def admin_dashboard(request):
    appointments = Appointment.objects.all()

    total_revenue = appointments.filter(status='completed') \
        .aggregate(Sum('package__price'))['package__price__sum'] or 0

    context = {
        'total_appointments': appointments.count(),
        'pending_count': appointments.filter(status='pending').count(),
        'accepted_count': appointments.filter(status='accepted').count(),
        'rejected_count': appointments.filter(status='rejected').count(),
        'completed_count': appointments.filter(status='completed').count(),
        'cancelled_count': appointments.filter(status='cancelled').count(),
        'archived_count': appointments.filter(status='archived').count(),
        'total_revenue': total_revenue,
    }

    return render(request, 'appointments/admin/dashboard.html', context)


# ==============================
# PACKAGE MANAGEMENT
# ==============================

@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def admin_package_list(request):
    packages = Package.objects.all().order_by('-created_at')

    return render(request, 'appointments/admin/package_list.html', {
        'packages': packages
    })



@login_required
def package_list(request):

    if request.user.is_staff or request.user.is_superuser:
        return redirect('admin_dashboard')

    packages = Package.objects.filter(is_active=True)

    return render(request, 'appointments/package_list.html', {
        'packages': packages
    })


@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def admin_package_create(request):
    form = PackageForm(request.POST or None)

    if form.is_valid():
        form.save()
        messages.success(request, 'Package created successfully.')
        return redirect('admin_package_list')

    return render(request, 'appointments/admin/package_form.html', {
        'form': form,
        'form_title': 'Create Package'
    })


@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def admin_package_edit(request, pk):
    package = get_object_or_404(Package, pk=pk)
    form = PackageForm(request.POST or None, instance=package)

    if form.is_valid():
        form.save()
        messages.success(request, 'Package updated successfully.')
        return redirect('admin_package_list')

    return render(request, 'appointments/admin/package_form.html', {
        'form': form,
        'form_title': 'Edit Package'
    })

@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def admin_package_toggle(request, pk):
    package = get_object_or_404(Package, pk=pk)
    package.is_active = not package.is_active
    package.save()

    return redirect('admin_package_list')


# ==============================
# APPOINTMENT MANAGEMENT
# ==============================

@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def admin_appointment_list(request):
    appointments = Appointment.objects.exclude(status='archived') \
        .select_related('customer', 'package') \
        .order_by('-created_at')

    return render(request, 'appointments/admin/appointment_list.html', {
        'appointments': appointments
    })



@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def admin_appointment_detail(request, pk):
    appointment = get_object_or_404(
        Appointment.objects.select_related('customer', 'package'),
        pk=pk
    )

    return render(request, 'appointments/admin/appointment_detail.html', {
        'appointment': appointment
    })



@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def admin_appointment_status(request, pk, status):
    appointment = get_object_or_404(Appointment, pk=pk)

    allowed_statuses = [
        'accepted',
        'rejected',
        'completed',
        'cancelled',
        'archived'
    ]

    if status in allowed_statuses:
        appointment.status = status
        appointment.save()
        messages.success(request, f'Appointment marked as {status}.')

    return redirect('admin_appointment_detail', pk=pk)



@login_required
@user_passes_test(is_admin, login_url='appointment_dashboard')
def admin_archived_list(request):
    appointments = Appointment.objects.filter(status='archived') \
        .select_related('customer', 'package') \
        .order_by('-created_at')

    return render(request, 'appointments/admin/archived_list.html', {
        'appointments': appointments
    })


