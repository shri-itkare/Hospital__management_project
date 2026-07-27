"""
Pharmacy module - FRONTEND ONLY.
------------------------------------------------------------
TODO (future backend work):
  - Models: Medicine (inventory), MedicineStock/Batch (expiry, qty), MedicineSale/Dispense
  - Low-stock & near-expiry alerts (real querysets instead of mock flags)
  - Link dispensing to emr.Prescription once EMR backend exists
"""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

MOCK_MEDICINES = [
    {'id': 'MED-001', 'name': 'Paracetamol 500mg', 'category': 'Analgesic', 'stock': 1200, 'unit': 'Tablets',
     'price': 1.5, 'expiry': '2027-03-01', 'status': 'In Stock'},
    {'id': 'MED-002', 'name': 'Amoxicillin 250mg', 'category': 'Antibiotic', 'stock': 45, 'unit': 'Capsules',
     'price': 4.0, 'expiry': '2026-09-15', 'status': 'Low Stock'},
    {'id': 'MED-003', 'name': 'Amlodipine 5mg', 'category': 'Cardiac', 'stock': 300, 'unit': 'Tablets',
     'price': 2.2, 'expiry': '2027-01-10', 'status': 'In Stock'},
    {'id': 'MED-004', 'name': 'Insulin Glargine', 'category': 'Antidiabetic', 'stock': 12, 'unit': 'Vials',
     'price': 350.0, 'expiry': '2026-08-05', 'status': 'Expiring Soon'},
    {'id': 'MED-005', 'name': 'ORS Sachets', 'category': 'Rehydration', 'stock': 0, 'unit': 'Sachets',
     'price': 8.0, 'expiry': '2027-05-20', 'status': 'Out of Stock'},
]


@login_required
def medicine_list(request):
    return render(request, 'pharmacy/medicine_list.html', {'medicines': MOCK_MEDICINES})


@login_required
def medicine_form(request):
    return render(request, 'pharmacy/medicine_form.html', {})


@login_required
def medicine_detail(request, pk):
    med = next((m for m in MOCK_MEDICINES if m['id'] == pk), MOCK_MEDICINES[0])
    return render(request, 'pharmacy/medicine_detail.html', {'medicine': med})


@login_required
def dispense_form(request):
    return render(request, 'pharmacy/dispense_form.html', {'medicines': MOCK_MEDICINES})
