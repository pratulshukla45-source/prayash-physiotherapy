# Home page URL configuration

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path("doctor-login/", views.doctor_login, name="doctor_login"),
    path("doctor-dashboard/", views.doctor_dashboard, name="doctor_dashboard"),
    path("doctor-logout/", views.doctor_logout, name="doctor_logout"),
    path("doctor-dashboard/appointment/<int:appointment_id>/status/",views.update_appointment_status,name="update_appointment_status",),
]
