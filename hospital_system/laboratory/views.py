"""
Laboratory module - FRONTEND ONLY.
------------------------------------------------------------
TODO (future backend work):
  - Models: LabTest (catalog), LabTestRequest, LabReport (FileField for PDF/image reports)
  - Link to patients.Patient + doctors.Doctor (requesting doctor)
  - Status workflow: Requested -> Sample Collected -> In Progress -> Completed
"""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

MOCK_TESTS = [
    {'id': 'LAB-9001', 'patient_name': 'Rohan Sharma', 'test_name': 'Complete Blood Count (CBC)',
     'requested_by': 'Dr. Anjali Mehta', 'date': '2026-07-21', 'status': 'Completed', 'result': 'Normal'},
    {'id': 'LAB-9002', 'patient_name': 'Amit Verma', 'test_name': 'Dengue NS1 Antigen',
     'requested_by': 'Dr. Suresh Iyer', 'date': '2026-07-15', 'status': 'Completed', 'result': 'Positive'},
    {'id': 'LAB-9003', 'patient_name': 'Sneha Joshi', 'test_name': 'Chest X-Ray',
     'requested_by': 'Dr. Anjali Mehta', 'date': '2026-07-21', 'status': 'In Progress', 'result': '-'},
    {'id': 'LAB-9004', 'patient_name': 'Priya Nair', 'test_name': 'Urine Routine',
     'requested_by': 'Dr. Kavita Rao', 'date': '2026-07-22', 'status': 'Sample Collected', 'result': '-'},
]

MOCK_TEST_CATALOG = [
    {'name': 'Complete Blood Count (CBC)', 'category': 'Hematology', 'price': 350},
    {'name': 'Lipid Profile', 'category': 'Biochemistry', 'price': 600},
    {'name': 'Liver Function Test (LFT)', 'category': 'Biochemistry', 'price': 700},
    {'name': 'Dengue NS1 Antigen', 'category': 'Serology', 'price': 900},
    {'name': 'Chest X-Ray', 'category': 'Radiology', 'price': 500},
    {'name': 'Urine Routine', 'category': 'Pathology', 'price': 200},
]


@login_required
def lab_test_list(request):
    return render(request, 'laboratory/test_list.html', {'tests': MOCK_TESTS})


@login_required
def lab_test_form(request):
    return render(request, 'laboratory/test_form.html', {'catalog': MOCK_TEST_CATALOG})


@login_required
def lab_test_detail(request, pk):
    test = next((t for t in MOCK_TESTS if t['id'] == pk), MOCK_TESTS[0])
    return render(request, 'laboratory/test_detail.html', {'test': test})


@login_required
def lab_catalog(request):
    return render(request, 'laboratory/catalog.html', {'catalog': MOCK_TEST_CATALOG})
