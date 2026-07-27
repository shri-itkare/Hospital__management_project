"""
Blood Bank module - FRONTEND ONLY.
------------------------------------------------------------
TODO (future backend work):
  - Models: BloodInventory (per blood group, units available), BloodDonor, BloodDonation, BloodRequest
  - Expiry tracking for blood units, donor eligibility (last donation date)
"""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

MOCK_INVENTORY = [
    {'blood_group': 'A+', 'units_available': 24, 'status': 'Sufficient'},
    {'blood_group': 'A-', 'units_available': 5, 'status': 'Low'},
    {'blood_group': 'B+', 'units_available': 18, 'status': 'Sufficient'},
    {'blood_group': 'B-', 'units_available': 3, 'status': 'Critical'},
    {'blood_group': 'AB+', 'units_available': 9, 'status': 'Sufficient'},
    {'blood_group': 'AB-', 'units_available': 2, 'status': 'Critical'},
    {'blood_group': 'O+', 'units_available': 30, 'status': 'Sufficient'},
    {'blood_group': 'O-', 'units_available': 6, 'status': 'Low'},
]

MOCK_DONORS = [
    {'id': 'DNR-101', 'name': 'Vikram Singh', 'blood_group': 'O+', 'phone': '9876543210',
     'last_donation': '2026-05-12', 'eligible': True},
    {'id': 'DNR-102', 'name': 'Anita Desai', 'blood_group': 'A-', 'phone': '9876501234',
     'last_donation': '2026-07-01', 'eligible': False},
    {'id': 'DNR-103', 'name': 'Ramesh Kulkarni', 'blood_group': 'B+', 'phone': '9123456780',
     'last_donation': '2026-02-20', 'eligible': True},
]


@login_required
def inventory_list(request):
    return render(request, 'bloodbank/inventory_list.html', {'inventory': MOCK_INVENTORY})


@login_required
def donor_list(request):
    return render(request, 'bloodbank/donor_list.html', {'donors': MOCK_DONORS})


@login_required
def donor_form(request):
    return render(request, 'bloodbank/donor_form.html', {})


@login_required
def request_form(request):
    return render(request, 'bloodbank/request_form.html', {'inventory': MOCK_INVENTORY})
