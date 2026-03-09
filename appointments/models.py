from django.db import models
from django.contrib.auth.models import User

class Department(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='departments/', blank=True, null=True)

    def __str__(self):
        return self.name

class Doctor(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    biography = models.TextField(blank=True)
    image = models.ImageField(upload_to='doctors/', blank=True, null=True)
    is_online_available = models.BooleanField(default=True)
    is_physical_available = models.BooleanField(default=True)
    
    # Simple availability: working hours
    # In a real app, this would be more complex
    start_time = models.TimeField(help_text="Start of working hours", default='09:00')
    end_time = models.TimeField(help_text="End of working hours", default='17:00')

    def __str__(self):
        return self.name

class Appointment(models.Model):
    TYPES = (
        ('online', 'Online'),
        ('physical', 'Physical'),
    )
    STATUS = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    # Storing department for convenience, but could be derived from doctor
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True)
    date = models.DateField()
    time = models.TimeField()
    appointment_type = models.CharField(max_length=10, choices=TYPES)
    status = models.CharField(max_length=10, choices=STATUS, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    
    location = models.CharField(max_length=200, blank=True, help_text="Physical location or Meeting Link")

    class Meta:
        unique_together = ('doctor', 'date', 'time') # Prevent double booking

    def __str__(self):
        return f"{self.user.username} - {self.doctor.name} - {self.date}"
