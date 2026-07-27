from django.conf import settings
from django.db import models
from django.urls import reverse


class Department(models.Model):
    """Hospital departments e.g. Cardiology, Orthopedics, used by Doctors & IPD wards."""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Doctor(models.Model):
    class Availability(models.TextChoices):
        AVAILABLE = 'AVAILABLE', 'Available'
        ON_LEAVE = 'ON_LEAVE', 'On Leave'
        BUSY = 'BUSY', 'In Surgery / Busy'
        OFF_DUTY = 'OFF_DUTY', 'Off Duty'

    doctor_id = models.CharField(max_length=20, unique=True, editable=False, blank=True)
    user_account = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
                                         null=True, blank=True, related_name='doctor_profile',
                                         help_text="Linked login account (optional)")

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, related_name='doctors')
    specialization = models.CharField(max_length=150)
    qualification = models.CharField(max_length=200, help_text="e.g. MBBS, MD (Cardiology)")
    registration_number = models.CharField(max_length=50, blank=True, help_text="Medical council reg. number")
    years_of_experience = models.PositiveIntegerField(default=0)

    phone_number = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)

    consultation_fee = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    availability_status = models.CharField(max_length=15, choices=Availability.choices,
                                            default=Availability.AVAILABLE)
    available_days = models.CharField(max_length=100, blank=True,
                                       help_text="e.g. Mon,Tue,Wed,Thu,Fri")
    available_time_start = models.TimeField(null=True, blank=True)
    available_time_end = models.TimeField(null=True, blank=True)

    profile_photo = models.ImageField(upload_to='doctors/photos/', blank=True, null=True)
    bio = models.TextField(blank=True)

    date_joined = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['first_name']

    def save(self, *args, **kwargs):
        if not self.doctor_id:
            last = Doctor.objects.order_by('id').last()
            next_id = (last.id + 1) if last else 1
            self.doctor_id = f"DOC-{next_id:05d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name} ({self.specialization})"

    @property
    def full_name(self):
        return f"Dr. {self.first_name} {self.last_name}"

    def get_absolute_url(self):
        return reverse('doctors:detail', kwargs={'pk': self.pk})
