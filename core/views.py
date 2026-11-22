# View functions for handling appointment requests
import logging
from datetime import date

from django.utils import timezone
from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.core.mail import send_mail
from django.core.validators import validate_email
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Appointment

logger = logging.getLogger(__name__)
# Home view for handling appointment requests
def home(request):
    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        phone = request.POST.get("phone", "").strip()
        email = request.POST.get("email", "").strip()
        appointment_date = request.POST.get("date", "").strip()
        message = request.POST.get("message", "").strip()
     

        if not name or not phone or not email or not appointment_date:
            messages.error(request, "Please fill in all required fields.")
            return redirect("home")

        if not phone.isdigit() or len(phone) != 10:
            messages.error(request, "Please enter a valid 10-digit phone number.")
            return redirect("home")

        try:
            selected_date = date.fromisoformat(appointment_date)
        except ValueError:
            messages.error(request, "Please select a valid appointment date.")
            return redirect("home")

        if selected_date < timezone.localdate():
            messages.error(request, "Please select today or a future date.")
            return redirect("home")


       # Email validation
        try:
            validate_email(email)
        except ValidationError:
            messages.error(request, "Please enter a valid email address.")
            return redirect("home")
        
        # Save appointment
        appointment = Appointment.objects.create(
            name=name,
            phone=phone,
            email=email,
            date=selected_date,
            message=message,
        )

        # Send email notifications
        try:
            # Doctor ko email notification
            doctor_email = getattr(
                settings, "CLINIC_NOTIFICATION_EMAIL", ""
            )

            if doctor_email:
                send_mail(
                    subject="New Appointment Request - Prayash Physiotherapy",
                    message=(
                        f"New appointment request received.\n\n"
                        f"Patient Name: {appointment.name}\n"
                        f"Phone: {appointment.phone}\n"
                        f"Email: {appointment.email}\n"
                        f"Appointment Date: {appointment.date}\n"
                        f"Message: {appointment.message or 'No message'}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[doctor_email],
                    fail_silently=False,
                )

            # Patient ko confirmation email
            send_mail(
                subject="Appointment Request Received - Prayash Physiotherapy",
                message=(
                    f"Dear {appointment.name},\n\n"
                    f"Your appointment request has been received.\n"
                    f"Preferred Date: {appointment.date}\n\n"
                    f"Our clinic will contact you to confirm your appointment.\n\n"
                    f"Thank you,\nPrayash Physiotherapy"
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[appointment.email],
                fail_silently=False,
            )

        except Exception:
            logger.exception(
                "Email notification failed for appointment ID: %s",
                appointment.id,
            )

        messages.success(
            request,
            "Your appointment request has been submitted successfully!"
        )
        return redirect("home")

    return render(request, "core/home.html")

# Doctor login view
def doctor_login(request):
    if request.user.is_authenticated:
        if request.user.is_staff:
            return redirect("doctor_dashboard")

        logout(request)
        messages.error(
            request,
            "You are not authorized to access this page."
        )
        return redirect("doctor_login")

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None and user.is_active and user.is_staff:
            login(request, user)
            return redirect("doctor_dashboard")

        messages.error(
            request,
            "Invalid login details or access not permitted."
        )

    return render(request, "core/doctor_login.html")

# Doctor dashboard view with appointment management
@login_required(login_url="doctor_login")
def doctor_dashboard(request):
    if not request.user.is_staff:
        logout(request)
        messages.error(
            request,
            "You are not authorized to access this page."
        )
        return redirect("doctor_login")

    appointments = Appointment.objects.order_by("-created_at")

    # Search filter
    search_query = request.GET.get("q", "").strip()

    # Status filter
    selected_status = request.GET.get("status", "").strip()

    # Date filter
    selected_date = request.GET.get("date", "").strip()

    if search_query:
        appointments = appointments.filter(
            Q(name__icontains=search_query)
            | Q(phone__icontains=search_query)
            | Q(email__icontains=search_query)
        )

    allowed_statuses = [
        choice[0] for choice in Appointment.STATUS_CHOICES
    ]

    if selected_status in allowed_statuses:
        appointments = appointments.filter(status=selected_status)
    else:
        selected_status = ""

    if selected_date:
        try:
            date.fromisoformat(selected_date)
            appointments = appointments.filter(date=selected_date)
        except ValueError:
            selected_date = ""

    context = {
        "total_appointments": Appointment.objects.count(),
        "pending_count": Appointment.objects.filter(status="Pending").count(),
        "confirmed_count": Appointment.objects.filter(status="Confirmed").count(),
        "completed_count": Appointment.objects.filter(status="Completed").count(),
        "rejected_count": Appointment.objects.filter(status="Rejected").count(),
        "appointments": appointments[:50],
        "search_query": search_query,
        "selected_status": selected_status,
        "selected_date": selected_date,
        "status_choices": Appointment.STATUS_CHOICES,
    }

    return render(request, "core/doctor_dashboard.html", context)

# Doctor logout view
@login_required(login_url="doctor_login")
@require_POST
def doctor_logout(request):
    logout(request)
    messages.success(request, "You have been logged out successfully.")
    return redirect("doctor_login")



# Update appointment status view

@login_required(login_url="doctor_login")
@require_POST
def update_appointment_status(request, appointment_id):
    if not request.user.is_staff:
        logout(request)
        messages.error(request, "You are not authorized.")
        return redirect("doctor_login")

    appointment = get_object_or_404(
        Appointment,
        id=appointment_id
    )

    new_status = request.POST.get("status", "").strip()

    allowed_statuses = [
        choice[0]
        for choice in Appointment.STATUS_CHOICES
    ]

    # Validate status
    if new_status not in allowed_statuses:
        messages.error(request, "Invalid appointment status.")
        return redirect("doctor_dashboard")

    # Avoid duplicate notification for unchanged status
    if appointment.status == new_status:
        messages.info(request, "Appointment status is unchanged.")
        return redirect("doctor_dashboard")

    old_status = appointment.status

    # Save status in database first
    appointment.status = new_status
    appointment.save(update_fields=["status"])

    # Send patient email notification
    try:
        if appointment.email:
            subject = (
                f"Appointment {new_status} - "
                "Prayash Healthcare Physiotherapy"
            )

            message = (
                f"Dear {appointment.name},\n\n"
                "Your appointment status has been updated.\n\n"
                f"Previous status: {old_status}\n"
                f"New status: {new_status}\n"
                f"Appointment date: {appointment.date}\n\n"
                "For any questions, please contact our clinic.\n\n"
                "Regards,\n"
                "Prayash Healthcare Physiotherapy"
            )

            send_mail(
                subject=subject,
                message=message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[appointment.email],
                fail_silently=False,
            )

            messages.success(
                request,
                f"Status updated to {new_status}. "
                "Patient notification email sent."
            )

        else:
            messages.warning(
                request,
                "Status updated, but patient email is missing."
            )

    except Exception:
        logger.exception(
            "Status email failed for appointment ID %s",
            appointment.id,
        )

        messages.warning(
            request,
            "Status updated, but patient email could not be sent."
        )

    return redirect("doctor_dashboard")
