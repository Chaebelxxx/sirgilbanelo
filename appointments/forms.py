from django import forms
from .models import Appointment, Package


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [
            'package',
            'event_date',
            'event_location',
            'customer_note',
        ]
        widgets = {
            'event_date': forms.DateInput(attrs={'type': 'date'}),
        }


class PackageForm(forms.ModelForm):
    class Meta:
        model = Package
        fields = [
            'name',
            'description',
            'pax',
            'price',
            'is_active',
        ]
