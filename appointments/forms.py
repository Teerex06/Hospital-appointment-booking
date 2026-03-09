from django import forms
from .models import Appointment

class AppointmentForm(forms.ModelForm):
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))

    class Meta:
        model = Appointment
        fields = ('date', 'time', 'appointment_type')
        widgets = {
            'appointment_type': forms.Select(attrs={'class': 'form-control'}),
        }
