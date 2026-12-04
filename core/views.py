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
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Appointment, Review, Notification

logger = logging.getLogger(__name__)
# Home view for handling appointment requests
# Patient review submission
@require_POST
def submit_review(request):
    patient_name = request.POST.get("patient_name", "").strip()
    rating = request.POST.get("rating", "").strip()
    review_text = request.POST.get("review", "").strip()
    consent = request.POST.get("consent_to_publish") == "on"

    if not patient_name or not rating or not review_text:
        messages.error(request, "Please fill in all review fields.", extra_tags="review")
        return redirect("home")

    if len(patient_name) > 100 or len(review_text) > 1000:
        messages.error(request, "Your review details are too long.", extra_tags="review")
        return redirect("home")

    try:
        rating_value = int(rating)
    except ValueError:
        messages.error(request, "Please select a valid star rating.", extra_tags="review")
        return redirect("home")

    if rating_value not in range(1, 6):
        messages.error(request, "Please select a rating between 1 and 5.", extra_tags="review")
        return redirect("home")

    if not consent:
        messages.error(
            request,
            "Please give consent before submitting your review.",
            extra_tags="review",
        )
        return redirect("home")

    review = Review.objects.create(
        patient_name=patient_name,
        rating=rating_value,
        review=review_text,
        consent_to_publish=True,
        status="Pending",
    )

    Notification.objects.create(
        title="New Patient Review",
        message=f"{review.patient_name} submitted a new {review.rating}-star review.",
        notification_type="Review",
        related_review=review,
    )

    # Email doctor about the new patient review, when configured
    try:
        doctor_email = getattr(settings, "CLINIC_NOTIFICATION_EMAIL", "")
        if doctor_email:
            send_mail(
                subject="New Patient Review - Prayash Physiotherapy",
                message=(
                    f"A new patient review has been submitted.\n\n"
                    f"Patient: {review.patient_name}\n"
                    f"Rating: {review.rating}/5\n"
                    f"Review: {review.review}\n\n"
                    "Please log in to the Doctor Dashboard to approve or reject it."
                ),
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[doctor_email],
                fail_silently=False,
            )
    except Exception:
        logger.exception("Email notification failed for review ID: %s", review.id)

    messages.success(
        request,
        "Thank you! Your review has been submitted for approval.",
        extra_tags="review",
    )
    return redirect("home")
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

        Notification.objects.create(
            title="New Appointment Request",
            message=f"{appointment.name} requested an appointment for {appointment.date}.",
            notification_type="Appointment",
            related_appointment=appointment,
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

    approved_reviews = Review.objects.filter(
        status="Approved",
        consent_to_publish=True
    )

    return render(
        request,
        "core/home.html",
        {"approved_reviews": approved_reviews}
    )

    return render(
        request,
        "core/home.html",
        {"approved_reviews": approved_reviews}
    )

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

    # Dashboard notifications
    notifications = Notification.objects.order_by("-created_at")[:10]
    unread_notifications_count = Notification.objects.filter(
        is_read=False
    ).count()

    # Review management data
    pending_reviews = Review.objects.filter(status="Pending")
    approved_reviews_count = Review.objects.filter(status="Approved").count()
    rejected_reviews_count = Review.objects.filter(status="Rejected").count()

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
        "pending_reviews": pending_reviews,
        "approved_reviews_count": approved_reviews_count,
        "rejected_reviews_count": rejected_reviews_count,
        "notifications": notifications,
        "unread_notifications_count": unread_notifications_count,
        "latest_notification_id": Notification.objects.order_by("-id").values_list("id", flat=True).first() or 0,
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

# Doctor review approval/rejection
@login_required(login_url="doctor_login")
@require_POST
def update_review_status(request, review_id):

    if not request.user.is_staff:
        logout(request)
        messages.error(
            request,
            "You are not authorized to perform this action.",
            extra_tags="review",
        )
        return redirect("doctor_login")

    review = get_object_or_404(Review, id=review_id)

    new_status = request.POST.get("status", "").strip()

    if new_status not in ["Approved", "Rejected"]:
        messages.error(request, "Invalid review status.", extra_tags="review")
        return redirect("doctor_dashboard")

    review.status = new_status
    review.save(update_fields=["status"])

    if new_status == "Approved":
        messages.success(request, "Patient review approved successfully.", extra_tags="review")
    else:
        messages.success(request, "Patient review rejected successfully.", extra_tags="review")

    return redirect("doctor_dashboard")



# Return new notifications to the open Doctor Dashboard browser
@login_required(login_url="doctor_login")
def browser_notifications(request):
    if not request.user.is_staff:
        return JsonResponse({"error": "Unauthorized"}, status=403)

    try:
        after_id = max(0, int(request.GET.get("after", "0")))
    except (TypeError, ValueError):
        return JsonResponse({"error": "Invalid notification cursor"}, status=400)

    new_notifications = Notification.objects.filter(
        id__gt=after_id
    ).order_by("id")[:20]

    data = [
        {
            "id": item.id,
            "title": item.title,
            "message": item.message,
            "type": item.notification_type,
        }
        for item in new_notifications
    ]

    return JsonResponse({"notifications": data})

# Mark a single doctor notification as read
@login_required(login_url="doctor_login")
@require_POST
def mark_notification_read(request, notification_id):
    if not request.user.is_staff:
        logout(request)
        messages.error(request, "You are not authorized.")
        return redirect("doctor_login")

    notification = get_object_or_404(
        Notification,
        id=notification_id
    )

    notification.is_read = True
    notification.save(update_fields=["is_read"])

    return redirect("doctor_dashboard")


# Mark all doctor notifications as read
@login_required(login_url="doctor_login")
@require_POST
def mark_all_notifications_read(request):
    if not request.user.is_staff:
        logout(request)
        messages.error(request, "You are not authorized.")
        return redirect("doctor_login")

    Notification.objects.filter(is_read=False).update(is_read=True)

    messages.success(request, "All notifications marked as read.")
    return redirect("doctor_dashboard")

