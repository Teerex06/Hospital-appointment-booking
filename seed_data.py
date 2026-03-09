import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospital_booking.settings')
django.setup()

from appointments.models import Department, Doctor

def seed_data():
    Department.objects.all().delete()
    Doctor.objects.all().delete()

    # Departments
    cardio = Department.objects.create(name='Cardiology', description='Heart and cardiovascular system care.')
    neuro = Department.objects.create(name='Neurology', description='Diagnosis and treatment of nervous system disorders.')
    pediatric = Department.objects.create(name='Pediatrics', description='Medical care for infants, children, and adolescents.')
    dental = Department.objects.create(name='Dental', description='Comprehensive oral health care.')

    # Doctors
    Doctor.objects.create(name='Dr. Sarah Smith', department=cardio, biography='Expert Cardiologist with 15 years experience.', start_time='09:00', end_time='17:00')
    Doctor.objects.create(name='Dr. James Wilson', department=cardio, biography='Specialist in heart surgery.', start_time='10:00', end_time='16:00')
    
    Doctor.objects.create(name='Dr. Emily Chen', department=neuro, biography='Leading Neurologist.', start_time='08:00', end_time='14:00')
    
    Doctor.objects.create(name='Dr. Michael Brown', department=pediatric, biography='Friendly Pediatrician loves kids.', start_time='09:00', end_time='18:00')
    
    Doctor.objects.create(name='Dr. Lisa Ray', department=dental, biography='Orthodontist specialist.', start_time='09:30', end_time='17:30')

    print("Database seeded successfully!")

if __name__ == '__main__':
    seed_data()
