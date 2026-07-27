from django.conf import settings
from django.db import models
from django.urls import reverse


class StaffMember(models.Model):
    """Non-doctor hospital staff: nurses, receptionists, pharmacists, lab technicians, accountants, etc."""

    class Designation(models.TextChoices):
        NURSE = 'NURSE', 'Nurse'
        RECEPTIONIST = 'RECEPTIONIST', 'Receptionist'
        PHARMACIST = 'PHARMACIST', 'Pharmacist'
        LAB_TECHNICIAN = 'LAB_TECHNICIAN', 'Lab Technician'
        ACCOUNTANT = 'ACCOUNTANT', 'Accountant'
        WARD_BOY = 'WARD_BOY', 'Ward Boy / Attendant'
        SECURITY = 'SECURITY', 'Security'
        HOUSEKEEPING = 'HOUSEKEEPING', 'Housekeeping'
        OTHER = 'OTHER', 'Other'

    class Shift(models.TextChoices):
        MORNING = 'MORNING', 'Morning (6AM - 2PM)'
        EVENING = 'EVENING', 'Evening (2PM - 10PM)'
        NIGHT = 'NIGHT', 'Night (10PM - 6AM)'
        GENERAL = 'GENERAL', 'General (9AM - 5PM)'

    staff_id = models.CharField(max_length=20, unique=True, editable=False, blank=True)
    user_account = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                         null=True, blank=True, related_name='staff_profile')

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True)
    designation = models.CharField(max_length=20, choices=Designation.choices)
    department = models.ForeignKey('doctors.Department', on_delete=models.SET_NULL,
                                    null=True, blank=True, related_name='staff_members')
    shift = models.CharField(max_length=10, choices=Shift.choices, default=Shift.GENERAL)

    phone_number = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    gender = models.CharField(max_length=1, choices=[('M', 'Male'), ('F', 'Female'), ('O', 'Other')], default='M')

    date_of_joining = models.DateField(null=True, blank=True)
    salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    profile_photo = models.ImageField(upload_to='staff/photos/', blank=True, null=True)

    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['first_name']

    def save(self, *args, **kwargs):
        if not self.staff_id:
            last = StaffMember.objects.order_by('id').last()
            next_id = (last.id + 1) if last else 1
            self.staff_id = f"STF-{next_id:05d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.full_name} ({self.get_designation_display()})"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def get_absolute_url(self):
        return reverse('staff:detail', kwargs={'pk': self.pk})
