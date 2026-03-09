from django.urls import path
from . import views

app_name = 'appointments'

urlpatterns = [
    path('setup/', views.booking_department, name='department_list'), # Entry point
    path('department/<int:dept_id>/', views.doctor_list, name='doctor_list'),
    path('book/<int:doctor_id>/', views.appointment_create, name='appointment_create'),
    path('confirmation/<int:pk>/', views.appointment_confirmation, name='appointment_confirmation'),
]
