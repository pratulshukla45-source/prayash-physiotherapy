# Home page URL configuration

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path("doctor-login/", views.doctor_login, name="doctor_login"),
    path("doctor-dashboard/", views.doctor_dashboard, name="doctor_dashboard"),
    path("doctor-logout/", views.doctor_logout, name="doctor_logout"),
    path("doctor-dashboard/appointment/<int:appointment_id>/status/",views.update_appointment_status,name="update_appointment_status",),
    path("submit-review/", views.submit_review, name="submit_review"),
    path("doctor-dashboard/notification/<int:notification_id>/read/", views.mark_notification_read, name="mark_notification_read"),
    path("doctor-dashboard/notifications/read-all/", views.mark_all_notifications_read, name="mark_all_notifications_read"),
    path("doctor-dashboard/notifications/poll/", views.browser_notifications, name="browser_notifications"),
    path("doctor-dashboard/review/<int:review_id>/status/",views.update_review_status,name="update_review_status",),
]

