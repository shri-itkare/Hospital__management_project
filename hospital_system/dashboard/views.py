import json
from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import render
from django.utils import timezone

from patients.models import Patient
from doctors.models import Doctor, Department
from staff.models import StaffMember
from appointments.models import Appointment


@login_required
def dashboard_home(request):
    today = timezone.now().date()
    week_start = today - timedelta(days=6)

    total_patients = Patient.objects.count()
    total_doctors = Doctor.objects.filter(is_active=True).count()
    total_staff = StaffMember.objects.filter(is_active=True).count()
    todays_appointments = Appointment.objects.filter(appointment_date=today)
    todays_appointments_count = todays_appointments.count()

    pending_appointments = Appointment.objects.filter(
        status__in=[Appointment.Status.SCHEDULED, Appointment.Status.CONFIRMED]
    ).count()
    completed_today = todays_appointments.filter(status=Appointment.Status.COMPLETED).count()

    # Appointments trend - last 7 days (for line chart)
    trend_labels = []
    trend_data = []
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        trend_labels.append(day.strftime('%d %b'))
        trend_data.append(Appointment.objects.filter(appointment_date=day).count())

    # Appointment status breakdown (for doughnut chart)
    status_counts = Appointment.objects.values('status').annotate(count=Count('id'))
    status_labels = [dict(Appointment.Status.choices).get(s['status'], s['status']) for s in status_counts]
    status_data = [s['count'] for s in status_counts]

    # Doctors per department (for bar chart)
    dept_counts = Department.objects.annotate(doc_count=Count('doctors')).values('name', 'doc_count')
    dept_labels = [d['name'] for d in dept_counts]
    dept_data = [d['doc_count'] for d in dept_counts]

    # Gender distribution of patients (for pie chart)
    gender_counts = Patient.objects.values('gender').annotate(count=Count('id'))
    gender_labels = [dict(Patient.Gender.choices).get(g['gender'], g['gender']) for g in gender_counts]
    gender_data = [g['count'] for g in gender_counts]

    recent_patients = Patient.objects.order_by('-registered_on')[:5]
    upcoming_appointments = Appointment.objects.filter(
        appointment_date__gte=today
    ).select_related('patient', 'doctor').order_by('appointment_date', 'appointment_time')[:6]

    context = {
        'total_patients': total_patients,
        'total_doctors': total_doctors,
        'total_staff': total_staff,
        'todays_appointments_count': todays_appointments_count,
        'pending_appointments': pending_appointments,
        'completed_today': completed_today,
        'recent_patients': recent_patients,
        'upcoming_appointments': upcoming_appointments,

        'trend_labels': json.dumps(trend_labels),
        'trend_data': json.dumps(trend_data),
        'status_labels': json.dumps(status_labels),
        'status_data': json.dumps(status_data),
        'dept_labels': json.dumps(dept_labels),
        'dept_data': json.dumps(dept_data),
        'gender_labels': json.dumps(gender_labels),
        'gender_data': json.dumps(gender_data),
    }
    return render(request, 'dashboard/home.html', context)
