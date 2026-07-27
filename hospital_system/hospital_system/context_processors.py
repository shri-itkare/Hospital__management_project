"""
Global context processor - makes small counters available in the base
template (e.g. sidebar badges) without repeating queries in every view.
"""
from django.utils import timezone


def sidebar_counts(request):
    if not request.user.is_authenticated:
        return {}
    try:
        from appointments.models import Appointment
        todays_count = Appointment.objects.filter(appointment_date=timezone.now().date()).count()
    except Exception:
        todays_count = 0
    return {'sidebar_todays_appointments': todays_count}
