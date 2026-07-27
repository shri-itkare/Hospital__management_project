"""
EMR (Electronic Medical Records) module - FRONTEND ONLY.
------------------------------------------------------------
TODO (future backend work):
  - Models: MedicalRecord, Prescription, PrescriptionItem, Diagnosis,
    VitalSigns, MedicalDocument (FileField for uploaded reports)
  - Link each record to patients.Patient + doctors.Doctor
  - Real CRUD views + file upload handling with validation
"""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

MOCK_RECORDS = [
    {'id': 'EMR-3001', 'patient_name': 'Rohan Sharma', 'date': '2026-07-20', 'doctor': 'Dr. Anjali Mehta',
     'diagnosis': 'Hypertension, Stage 1', 'vitals': 'BP 140/90, Pulse 82, Temp 98.6F', 'type': 'Consultation'},
    {'id': 'EMR-3002', 'patient_name': 'Priya Nair', 'date': '2026-07-19', 'doctor': 'Dr. Kavita Rao',
     'diagnosis': 'Routine antenatal checkup - 32 weeks', 'vitals': 'BP 118/76, Pulse 78, Temp 98.2F', 'type': 'Follow-up'},
    {'id': 'EMR-3003', 'patient_name': 'Amit Verma', 'date': '2026-07-15', 'doctor': 'Dr. Suresh Iyer',
     'diagnosis': 'Dengue fever - recovering', 'vitals': 'BP 110/70, Pulse 90, Temp 100.4F', 'type': 'Admission'},
]

MOCK_PRESCRIPTIONS = [
    {'id': 'RX-5001', 'patient_name': 'Rohan Sharma', 'date': '2026-07-20', 'doctor': 'Dr. Anjali Mehta',
     'medicines': [
        {'name': 'Amlodipine 5mg', 'dosage': '1 tablet', 'frequency': 'Once daily', 'duration': '30 days'},
        {'name': 'Aspirin 75mg', 'dosage': '1 tablet', 'frequency': 'Once daily', 'duration': '30 days'},
     ]},
    {'id': 'RX-5002', 'patient_name': 'Sneha Joshi', 'date': '2026-07-21', 'doctor': 'Dr. Anjali Mehta',
     'medicines': [
        {'name': 'Azithromycin 250mg', 'dosage': '1 tablet', 'frequency': 'Twice daily', 'duration': '5 days'},
        {'name': 'Paracetamol 500mg', 'dosage': '1 tablet', 'frequency': 'As needed', 'duration': '5 days'},
     ]},
]


@login_required
def emr_list(request):
    return render(request, 'emr/emr_list.html', {'records': MOCK_RECORDS})


@login_required
def emr_detail(request, pk):
    record = next((r for r in MOCK_RECORDS if r['id'] == pk), MOCK_RECORDS[0])
    return render(request, 'emr/emr_detail.html', {'record': record})


@login_required
def emr_form(request):
    return render(request, 'emr/emr_form.html', {})


@login_required
def prescription_list(request):
    return render(request, 'emr/prescription_list.html', {'prescriptions': MOCK_PRESCRIPTIONS})


@login_required
def prescription_form(request):
    return render(request, 'emr/prescription_form.html', {})


@login_required
def prescription_detail(request, pk):
    rx = next((r for r in MOCK_PRESCRIPTIONS if r['id'] == pk), MOCK_PRESCRIPTIONS[0])
    return render(request, 'emr/prescription_detail.html', {'prescription': rx})
