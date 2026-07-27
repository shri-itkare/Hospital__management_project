"""
IPD (In-Patient Department) module - FRONTEND ONLY.
------------------------------------------------------------
Backend models/views are NOT implemented yet. These views render
static/mock data so the UI (ward & bed management, admissions,
discharge summary) is ready to be wired up to real models later.

TODO (future backend work):
  - Create models: Ward, Bed, Admission (link to patients.Patient, doctors.Doctor)
  - Replace MOCK_* data below with real querysets
  - Add CreateView/UpdateView/DeleteView + forms for admission/discharge
"""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

MOCK_WARDS = [
    {'name': 'General Ward', 'total_beds': 20, 'occupied': 14, 'available': 6},
    {'name': 'ICU', 'total_beds': 10, 'occupied': 8, 'available': 2},
    {'name': 'Maternity Ward', 'total_beds': 15, 'occupied': 6, 'available': 9},
    {'name': 'Pediatric Ward', 'total_beds': 12, 'occupied': 5, 'available': 7},
    {'name': 'Private Rooms', 'total_beds': 8, 'occupied': 3, 'available': 5},
]

MOCK_ADMISSIONS = [
    {'admission_id': 'IPD-000101', 'patient_name': 'Rohan Sharma', 'ward': 'ICU', 'bed_no': 'ICU-04',
     'doctor': 'Dr. Anjali Mehta', 'admission_date': '2026-07-18', 'status': 'Admitted', 'diagnosis': 'Post-surgical monitoring'},
    {'admission_id': 'IPD-000102', 'patient_name': 'Priya Nair', 'ward': 'Maternity Ward', 'bed_no': 'MW-02',
     'doctor': 'Dr. Kavita Rao', 'admission_date': '2026-07-20', 'status': 'Admitted', 'diagnosis': 'Delivery observation'},
    {'admission_id': 'IPD-000103', 'patient_name': 'Amit Verma', 'ward': 'General Ward', 'bed_no': 'GW-11',
     'doctor': 'Dr. Suresh Iyer', 'admission_date': '2026-07-15', 'status': 'Discharged', 'diagnosis': 'Dengue fever'},
    {'admission_id': 'IPD-000104', 'patient_name': 'Sneha Joshi', 'ward': 'Pediatric Ward', 'bed_no': 'PW-05',
     'doctor': 'Dr. Anjali Mehta', 'admission_date': '2026-07-21', 'status': 'Admitted', 'diagnosis': 'Viral pneumonia'},
]


@login_required
def ward_bed_status(request):
    return render(request, 'ipd/ward_status.html', {'wards': MOCK_WARDS})


@login_required
def admission_list(request):
    return render(request, 'ipd/admission_list.html', {'admissions': MOCK_ADMISSIONS})


@login_required
def admission_form(request):
    return render(request, 'ipd/admission_form.html', {'wards': MOCK_WARDS})


@login_required
def admission_detail(request, pk):
    admission = next((a for a in MOCK_ADMISSIONS if a['admission_id'] == pk), MOCK_ADMISSIONS[0])
    return render(request, 'ipd/admission_detail.html', {'admission': admission})
