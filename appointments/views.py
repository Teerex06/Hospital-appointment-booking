from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Department, Doctor, Appointment
from .forms import AppointmentForm

def booking_department(request):
    departments = Department.objects.all()
    return render(request, 'appointments/department_list.html', {'departments': departments})

def doctor_list(request, dept_id):
    department = get_object_or_404(Department, pk=dept_id)
    doctors = Doctor.objects.filter(department=department)
    return render(request, 'appointments/doctor_list.html', {'department': department, 'doctors': doctors})

@login_required
def appointment_create(request, doctor_id):
    doctor = get_object_or_404(Doctor, pk=doctor_id)
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.user = request.user
            appointment.doctor = doctor
            appointment.department = doctor.department
            
            # Simple logic to determine location
            if appointment.appointment_type == 'online':
                appointment.location = "Google Meet Link"
            else:
                appointment.location = "Room 302, 3rd Floor, Main Building"
            
            appointment.save()
            return redirect('appointments:appointment_confirmation', pk=appointment.pk)
    else:
        form = AppointmentForm()
    return render(request, 'appointments/appointment_form.html', {'doctor': doctor, 'form': form})

@login_required
def appointment_confirmation(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk, user=request.user)
    return render(request, 'appointments/confirmation.html', {'appointment': appointment})
