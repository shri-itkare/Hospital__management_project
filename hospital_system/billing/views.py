"""
Billing module - FRONTEND ONLY.
------------------------------------------------------------
TODO (future backend work):
  - Models: Invoice, InvoiceItem, Payment
  - Link to patients.Patient, appointments.Appointment, ipd admissions
  - PDF invoice generation, payment gateway integration
"""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

MOCK_INVOICES = [
    {'id': 'INV-2001', 'patient_name': 'Rohan Sharma', 'date': '2026-07-20', 'type': 'OPD Consultation',
     'amount': 800, 'status': 'Paid'},
    {'id': 'INV-2002', 'patient_name': 'Amit Verma', 'date': '2026-07-16', 'type': 'IPD - General Ward',
     'amount': 24500, 'status': 'Partially Paid'},
    {'id': 'INV-2003', 'patient_name': 'Priya Nair', 'date': '2026-07-19', 'type': 'Lab Tests', 'amount': 1200,
     'status': 'Pending'},
    {'id': 'INV-2004', 'patient_name': 'Sneha Joshi', 'date': '2026-07-21', 'type': 'Pharmacy', 'amount': 560,
     'status': 'Paid'},
]


@login_required
def invoice_list(request):
    total_revenue = sum(i['amount'] for i in MOCK_INVOICES if i['status'] == 'Paid')
    pending_amount = sum(i['amount'] for i in MOCK_INVOICES if i['status'] != 'Paid')
    return render(request, 'billing/invoice_list.html', {
        'invoices': MOCK_INVOICES, 'total_revenue': total_revenue, 'pending_amount': pending_amount})


@login_required
def invoice_form(request):
    return render(request, 'billing/invoice_form.html', {})


@login_required
def invoice_detail(request, pk):
    invoice = next((i for i in MOCK_INVOICES if i['id'] == pk), MOCK_INVOICES[0])
    return render(request, 'billing/invoice_detail.html', {'invoice': invoice})
