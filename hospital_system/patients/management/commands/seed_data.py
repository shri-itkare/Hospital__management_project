"""
Management command to populate the database with sample/demo data
for testing the Hospital Management System.

Usage:
    python manage.py seed_data
"""
import random
from datetime import date, timedelta, time

from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone

from doctors.models import Department, Doctor
from staff.models import StaffMember
from patients.models import Patient
from appointments.models import Appointment

User = get_user_model()


class Command(BaseCommand):
    help = 'Seeds the database with sample data for the Hospital Management System'

    def handle(self, *args, **options):
        self.stdout.write(self.style.WARNING('Seeding Hospital Management System demo data...'))

        # ---- Admin user ----
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(
                username='admin', email='admin@hospital.example.com', password='admin123',
                first_name='System', last_name='Administrator', role=User.Role.ADMIN,
            )
            self.stdout.write(self.style.SUCCESS('Created superuser: admin / admin123'))
        else:
            self.stdout.write('Superuser "admin" already exists, skipping.')

        # ---- Departments ----
        dept_names = ['Cardiology', 'Orthopedics', 'Pediatrics', 'Gynecology',
                      'General Medicine', 'Neurology', 'Dermatology', 'ENT']
        departments = []
        for name in dept_names:
            dept, _ = Department.objects.get_or_create(name=name, defaults={
                'description': f'{name} department providing specialized care.'})
            departments.append(dept)
        self.stdout.write(self.style.SUCCESS(f'Ensured {len(departments)} departments.'))

        # ---- Doctors ----
        doctor_data = [
            ('Anjali', 'Mehta', 'Cardiology', 'Cardiologist', 'MBBS, MD (Cardiology)', 12, 800),
            ('Suresh', 'Iyer', 'General Medicine', 'General Physician', 'MBBS, MD', 15, 500),
            ('Kavita', 'Rao', 'Gynecology', 'Gynecologist', 'MBBS, MS (OBG)', 10, 700),
            ('Rajesh', 'Kumar', 'Orthopedics', 'Orthopedic Surgeon', 'MBBS, MS (Ortho)', 18, 900),
            ('Neha', 'Kapoor', 'Pediatrics', 'Pediatrician', 'MBBS, MD (Pediatrics)', 8, 600),
            ('Arjun', 'Nair', 'Neurology', 'Neurologist', 'MBBS, DM (Neurology)', 14, 1000),
        ]
        doctors = []
        for fn, ln, dept_name, spec, qual, exp, fee in doctor_data:
            dept = Department.objects.get(name=dept_name)
            doc, _ = Doctor.objects.get_or_create(
                first_name=fn, last_name=ln, defaults={
                    'department': dept, 'specialization': spec, 'qualification': qual,
                    'years_of_experience': exp, 'consultation_fee': fee,
                    'phone_number': f'9{random.randint(100000000, 999999999)}',
                    'email': f'{fn.lower()}.{ln.lower()}@hospital.example.com',
                    'available_days': 'Mon,Tue,Wed,Thu,Fri',
                    'available_time_start': time(9, 0), 'available_time_end': time(17, 0),
                })
            doctors.append(doc)
        self.stdout.write(self.style.SUCCESS(f'Ensured {len(doctors)} doctors.'))

        # ---- Staff ----
        staff_data = [
            ('Meera', 'Pillai', StaffMember.Designation.NURSE),
            ('Rakesh', 'Yadav', StaffMember.Designation.RECEPTIONIST),
            ('Sunita', 'Joshi', StaffMember.Designation.PHARMACIST),
            ('Deepak', 'Verma', StaffMember.Designation.LAB_TECHNICIAN),
            ('Pooja', 'Shah', StaffMember.Designation.ACCOUNTANT),
            ('Manoj', 'Tiwari', StaffMember.Designation.NURSE),
        ]
        for fn, ln, designation in staff_data:
            StaffMember.objects.get_or_create(
                first_name=fn, last_name=ln, defaults={
                    'designation': designation,
                    'phone_number': f'9{random.randint(100000000, 999999999)}',
                    'email': f'{fn.lower()}.{ln.lower()}@hospital.example.com',
                    'date_of_joining': date.today() - timedelta(days=random.randint(100, 1500)),
                })
        self.stdout.write(self.style.SUCCESS('Ensured sample staff members.'))

        # ---- Patients ----
        patient_data = [
            ('Rohan', 'Sharma', 'M', 'O+', '2026-07-20'),
            ('Priya', 'Nair', 'F', 'A+', '2026-07-19'),
            ('Amit', 'Verma', 'M', 'B+', '2026-07-15'),
            ('Sneha', 'Joshi', 'F', 'AB+', '2026-07-21'),
            ('Vikram', 'Singh', 'M', 'O-', '2026-06-10'),
            ('Anita', 'Desai', 'F', 'A-', '2026-06-15'),
            ('Karan', 'Malhotra', 'M', 'B-', '2026-05-22'),
            ('Divya', 'Menon', 'F', 'AB-', '2026-07-01'),
        ]
        patients = []
        for fn, ln, gender, bg, dob in patient_data:
            patient, _ = Patient.objects.get_or_create(
                first_name=fn, last_name=ln, defaults={
                    'gender': gender, 'blood_group': bg,
                    'date_of_birth': date.fromisoformat(dob) if False else None,
                    'age': random.randint(18, 70),
                    'phone_number': f'9{random.randint(100000000, 999999999)}',
                    'email': f'{fn.lower()}.{ln.lower()}@example.com',
                    'city': random.choice(['Mumbai', 'Pune', 'Delhi', 'Bangalore', 'Chennai']),
                    'state': 'Maharashtra',
                })
            patients.append(patient)
        self.stdout.write(self.style.SUCCESS(f'Ensured {len(patients)} patients.'))

        # ---- Appointments ----
        today = timezone.now().date()
        statuses = [Appointment.Status.SCHEDULED, Appointment.Status.CONFIRMED,
                    Appointment.Status.COMPLETED, Appointment.Status.CANCELLED]
        created_count = 0
        for i in range(20):
            patient = random.choice(patients)
            doctor = random.choice(doctors)
            appt_date = today + timedelta(days=random.randint(-6, 5))
            appt_time = time(random.randint(9, 16), random.choice([0, 15, 30, 45]))
            exists = Appointment.objects.filter(patient=patient, doctor=doctor, appointment_date=appt_date,
                                                 appointment_time=appt_time).exists()
            if not exists:
                Appointment.objects.create(
                    patient=patient, doctor=doctor, appointment_date=appt_date, appointment_time=appt_time,
                    appointment_type=random.choice(Appointment.AppointmentType.choices)[0],
                    status=random.choice(statuses),
                    reason_for_visit='Routine checkup / consultation',
                    consultation_fee=doctor.consultation_fee,
                    is_paid=random.choice([True, False]),
                )
                created_count += 1
        self.stdout.write(self.style.SUCCESS(f'Created {created_count} sample appointments.'))

        self.stdout.write(self.style.SUCCESS('\nSeed data complete! Login with username: admin / password: admin123'))
