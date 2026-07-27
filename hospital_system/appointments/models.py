from django.db import models
from django.urls import reverse

from patients.models import Patient
from doctors.models import Doctor


class Appointment(models.Model):
    """OPD (Out-Patient Department) appointment / consultation booking."""

    class Status(models.TextChoices):
        SCHEDULED = 'SCHEDULED', 'Scheduled'
        CONFIRMED = 'CONFIRMED', 'Confirmed'
        IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
        COMPLETED = 'COMPLETED', 'Completed'
        CANCELLED = 'CANCELLED', 'Cancelled'
        NO_SHOW = 'NO_SHOW', 'No Show'

    class AppointmentType(models.TextChoices):
        NEW = 'NEW', 'New Consultation'
        FOLLOW_UP = 'FOLLOW_UP', 'Follow-up'
        EMERGENCY = 'EMERGENCY', 'Emergency'

    appointment_number = models.CharField(max_length=20, unique=True, editable=False, blank=True)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')

    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    appointment_type = models.CharField(max_length=15, choices=AppointmentType.choices,
                                         default=AppointmentType.NEW)
    status = models.CharField(max_length=15, choices=Status.choices, default=Status.SCHEDULED)

    reason_for_visit = models.TextField(blank=True)
    symptoms = models.TextField(blank=True)
    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    is_paid = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    notes = models.TextField(blank=True, help_text="Internal notes / doctor remarks after visit")

    class Meta:
        ordering = ['-appointment_date', '-appointment_time']

    def save(self, *args, **kwargs):
        if not self.appointment_number:
            last = Appointment.objects.order_by('id').last()
            next_id = (last.id + 1) if last else 1
            self.appointment_number = f"APT-{next_id:06d}"
        if not self.consultation_fee and self.doctor_id:
            self.consultation_fee = self.doctor.consultation_fee
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.appointment_number} - {self.patient.full_name} with {self.doctor.full_name}"

    def get_absolute_url(self):
        return reverse('appointments:detail', kwargs={'pk': self.pk})
