# Admin Site

from django.contrib import admin
from django.utils.html import format_html
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'phone',
        'email',
        'date',
        'status_badge',
        'status',
        'created_at',
    )

    list_filter = ('status', 'date')
    search_fields = ('name', 'phone', 'email', 'message')
    list_editable = ('status',)
    ordering = ('-created_at',)

    @admin.display(description='Status')
    def status_badge(self, obj):
        colors = {
            'Pending': '#f59e0b',
            'Confirmed': '#16a34a',
            'Completed': '#2563eb',
            'Rejected': '#dc2626',
        }

        color = colors.get(obj.status, '#6b7280')

        return format_html(
            '<span style="background-color:{}; color:white; '
            'padding:5px 10px; border-radius:12px; '
            'font-weight:bold;">{}</span>',
            color,
            obj.status,
        )
