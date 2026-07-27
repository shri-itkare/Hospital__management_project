from django.db import models
from django.urls import reverse
from django.utils import timezone


class Patient(models.Model):
    """Core patient record used across OPD, IPD, EMR, billing, lab, pharmacy."""

    class Gender(models.TextChoices):
        MALE = 'M', 'Male'
        FEMALE = 'F', 'Female'
        OTHER = 'O', 'Other'

    class BloodGroup(models.TextChoices):
        A_POS = 'A+', 'A+'
        A_NEG = 'A-', 'A-'
        B_POS = 'B+', 'B+'
        B_NEG = 'B-', 'B-'
        AB_POS = 'AB+', 'AB+'
        AB_NEG = 'AB-', 'AB-'
        O_POS = 'O+', 'O+'
        O_NEG = 'O-', 'O-'
        UNKNOWN = 'UNK', 'Unknown'

    class MaritalStatus(models.TextChoices):
        SINGLE = 'SINGLE', 'Single'
        MARRIED = 'MARRIED', 'Married'
        DIVORCED = 'DIVORCED', 'Divorced'
        WIDOWED = 'WIDOWED', 'Widowed'

    # Unique hospital patient ID, e.g. PAT-000001
    patient_id = models.CharField(max_length=20, unique=True, editable=False, blank=True)

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    age = models.PositiveIntegerField(null=True, blank=True, help_text="Auto-estimated if DOB not provided")
    gender = models.CharField(max_length=1, choices=Gender.choices, default=Gender.MALE)
    blood_group = models.CharField(max_length=4, choices=BloodGroup.choices, default=BloodGroup.UNKNOWN)
    marital_status = models.CharField(max_length=10, choices=MaritalStatus.choices, blank=True)

    phone_number = models.CharField(max_length=15)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    state = models.CharField(max_length=100, blank=True)
    pincode = models.CharField(max_length=10, blank=True)

    emergency_contact_name = models.CharField(max_length=150, blank=True)
    emergency_contact_number = models.CharField(max_length=15, blank=True)
    emergency_contact_relation = models.CharField(max_length=50, blank=True)

    known_allergies = models.TextField(blank=True, help_text="Comma separated list of known allergies")
    chronic_conditions = models.TextField(blank=True, help_text="e.g. Diabetes, Hypertension")

    profile_photo = models.ImageField(upload_to='patients/photos/', blank=True, null=True)
    id_proof_document = models.FileField(upload_to='patients/documents/', blank=True, null=True,
                                          help_text="Aadhar/Passport/other ID proof")

    registered_on = models.DateTimeField(default=timezone.now)
    is_active = models.BooleanField(default=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ['-registered_on']

    def save(self, *args, **kwargs):
        if not self.patient_id:
            last = Patient.objects.order_by('id').last()
            next_id = (last.id + 1) if last else 1
            self.patient_id = f"PAT-{next_id:06d}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.patient_id} - {self.full_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

    def get_absolute_url(self):
        return reverse('patients:detail', kwargs={'pk': self.pk})

    def calculated_age(self):
        if self.date_of_birth:
            today = timezone.now().date()
            return today.year - self.date_of_birth.year - (
                (today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))
        return self.age
