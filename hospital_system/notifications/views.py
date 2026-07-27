"""
Notifications module - FRONTEND ONLY (Email/SMS ready).
------------------------------------------------------------
Backend scaffolding for sending email is already available via Django's
EMAIL_BACKEND setting (see hospital_system/settings.py) and can be wired
into these views with django.core.mail.send_mail(). SMS is stubbed via
SMS_GATEWAY_API_KEY / SMS_GATEWAY_SENDER_ID settings for future gateway
integration (e.g. Twilio, MSG91).

TODO (future backend work):
  - Model: Notification (recipient, channel, message, status, sent_at)
  - Celery/cron task to send appointment reminders, lab report alerts, low-stock alerts
  - Real send_mail()/SMS gateway API calls
"""
from django.contrib.auth.decorators import login_required
from django.shortcuts import render

MOCK_NOTIFICATIONS = [
    {'id': 1, 'channel': 'Email', 'recipient': 'rohan.sharma@example.com', 'subject': 'Appointment Reminder',
     'message': 'Your appointment with Dr. Anjali Mehta is tomorrow at 10:30 AM.', 'status': 'Sent', 'date': '2026-07-22'},
    {'id': 2, 'channel': 'SMS', 'recipient': '+91 98765 43210', 'subject': 'Lab Report Ready',
     'message': 'Your CBC report is ready. Visit the hospital portal to view.', 'status': 'Sent', 'date': '2026-07-21'},
    {'id': 3, 'channel': 'Email', 'recipient': 'pharmacy@hospital.example.com', 'subject': 'Low Stock Alert',
     'message': 'Amoxicillin 250mg stock is below threshold (45 units left).', 'status': 'Pending', 'date': '2026-07-22'},
    {'id': 4, 'channel': 'SMS', 'recipient': '+91 91234 56780', 'subject': 'Bill Payment Reminder',
     'message': 'INV-2003 of Rs. 1200 is pending. Please clear at earliest.', 'status': 'Failed', 'date': '2026-07-20'},
]


@login_required
def notification_list(request):
    return render(request, 'notifications/notification_list.html', {'notifications': MOCK_NOTIFICATIONS})


@login_required
def notification_form(request):
    return render(request, 'notifications/notification_form.html', {})
