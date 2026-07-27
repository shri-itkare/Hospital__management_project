# MediCare HMS — Hospital Management System (Django)

A modular, responsive Hospital Management System built with **Django 6** and
**Bootstrap 5**. It covers front-desk operations, clinical workflows,
pharmacy/lab/blood-bank inventories, billing, and a chart-driven dashboard.

Some modules are **fully wired to the database** (models, forms, views,
templates, validation, search, filtering, pagination). Others are
**frontend-only** for now — polished, responsive UI backed by mock/sample
data — so you can review the UX and plug in real models later. Every
frontend-only file is clearly commented with `FRONTEND ONLY` / `TODO` notes.

---

## ✅ Backend-complete modules (full CRUD, real DB models)

| Module | App | Notes |
|---|---|---|
| Authentication & Roles | `accounts` | Custom `User` model with roles (Admin, Doctor, Nurse, Receptionist, Pharmacist, Lab Tech, Accountant), login/logout, staff login management |
| Patient Registration & Management | `patients` | Full demographics, allergies, emergency contact, photo & ID upload, search/filter/pagination |
| Doctor Management | `doctors` | Doctor profiles, departments, specialization, fees, availability |
| Staff Management | `staff` | Nurses, receptionists, pharmacists, lab technicians, shifts, salary |
| OPD Appointments | `appointments` | Booking, status workflow, fee tracking, linked to patient & doctor |
| Dashboard & Analytics | `dashboard` | Live stat cards + Chart.js charts (trend, status breakdown, department load, gender split) computed from real data |

## 🎨 Frontend-only modules (UI ready, backend to be added later)

| Module | App | What's there today |
|---|---|---|
| IPD / Admissions | `ipd` | Ward & bed occupancy view, admission list/detail/form (sample data) |
| Electronic Medical Records | `emr` | Medical records + prescriptions UI, file-upload field mocked in form |
| Laboratory | `laboratory` | Test requests, statuses, results, test catalog |
| Pharmacy | `pharmacy` | Medicine inventory, stock/expiry badges, dispense form |
| Billing & Invoices | `billing` | Invoice list with revenue/pending stat cards, invoice detail/print |
| Blood Bank | `bloodbank` | Blood-group inventory grid, donor registry, request form |
| Notifications | `notifications` | Email/SMS log UI. `EMAIL_BACKEND` + SMS gateway settings are already configured in `settings.py`, ready for `send_mail()` / gateway API wiring |

Each frontend-only `views.py` has a docstring at the top listing the exact
models/views still needed — start there when you're ready to build out that
module's backend.

---

## 🏗️ Project structure

```
hospital_system/
├── manage.py
├── requirements.txt
├── hospital_system/          # Project settings, root urls, context processor
├── accounts/                 # Custom User model & auth (BACKEND COMPLETE)
├── patients/                 # Patient CRUD (BACKEND COMPLETE) + seed_data command
├── doctors/                  # Doctor & Department CRUD (BACKEND COMPLETE)
├── staff/                    # Staff CRUD (BACKEND COMPLETE)
├── appointments/             # OPD appointments CRUD (BACKEND COMPLETE)
├── dashboard/                # Charts & stats (BACKEND COMPLETE)
├── ipd/                      # FRONTEND ONLY
├── emr/                      # FRONTEND ONLY
├── laboratory/                # FRONTEND ONLY
├── pharmacy/                  # FRONTEND ONLY
├── billing/                   # FRONTEND ONLY
├── bloodbank/                 # FRONTEND ONLY
├── notifications/             # FRONTEND ONLY
├── templates/                 # Global base.html, login, dashboard, partials
├── static/css/style.css       # Custom theme (works with Bootstrap 5)
└── media/                     # Uploaded files (patient photos, docs, etc.)
```

Each app follows the same clean pattern: `models.py` → `forms.py` →
`views.py` (class-based views: `ListView`, `DetailView`, `CreateView`,
`UpdateView`, `DeleteView`) → `urls.py` (namespaced) → `templates/<app>/`.

---

## ⚙️ Installation & Setup

### 1. Prerequisites
- Python 3.10+
- pip

### 2. Clone / extract & create a virtual environment
```bash
cd hospital_system
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment (optional but recommended)
The project runs out of the box with safe development defaults (SQLite,
console email backend). For production, set these environment variables:

```bash
export DJANGO_SECRET_KEY="your-secret-key"
export DJANGO_DEBUG=False
export DJANGO_ALLOWED_HOSTS="yourdomain.com"
export EMAIL_BACKEND="django.core.mail.backends.smtp.EmailBackend"
export EMAIL_HOST="smtp.yourprovider.com"
export EMAIL_HOST_USER="you@example.com"
export EMAIL_HOST_PASSWORD="app-password"
```

### 5. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Load sample/demo data (recommended for testing)
```bash
python manage.py seed_data
```
This creates:
- Superuser login: **`admin` / `admin123`**
- 8 departments, 6 doctors, 6 staff members, 8 patients, ~20 appointments

Alternatively, create your own superuser:
```bash
python manage.py createsuperuser
```

### 7. Run the development server
```bash
python manage.py runserver
```
Visit **http://127.0.0.1:8000/** and log in with `admin` / `admin123`.

The Django admin is also available at **http://127.0.0.1:8000/admin/** for
quick data management of the backend-complete apps.

---

## 🧩 Key technical details

- **Django 6**, class-based views throughout the backend-complete apps.
- **Custom `AUTH_USER_MODEL`** (`accounts.User`) with a `role` field driving
  UI/permissions — extend `Role` choices as needed.
- **Bootstrap 5 + Bootstrap Icons + Chart.js** via CDN — no frontend build
  step required.
- **Responsive sidebar layout** (`templates/base.html`) — collapses to an
  off-canvas menu on mobile (`< 992px`).
- **Search, filtering & pagination** implemented on every backend-complete
  list view (`?q=`, plus model-specific filters like `?gender=`, `?status=`,
  `?department=`, `?doctor=`, `?date=`).
- **File uploads** already wired for patient photos/ID proof, doctor/staff
  photos (`MEDIA_ROOT` / `MEDIA_URL` configured; served via Django in DEBUG).
- **Auto-generated human-friendly IDs** — `PAT-000001`, `DOC-00001`,
  `STF-00001`, `APT-000001` — assigned in each model's `save()`.
- **Notifications settings ready**: `EMAIL_BACKEND`, `EMAIL_HOST*`,
  `SMS_GATEWAY_API_KEY`, `SMS_GATEWAY_SENDER_ID` are all defined in
  `settings.py` so the future `notifications` backend just needs to call
  `django.core.mail.send_mail()` / your SMS provider's API.
- **Cross-module wiring**: patient & doctor detail pages already pull in
  related `Appointment` records (with `try/except` guards so nothing breaks
  before later modules add their own foreign keys, e.g. IPD admissions,
  lab tests).

---

## 🚀 Suggested order for building out the remaining backends

1. **EMR** — `MedicalRecord`, `Prescription`, `PrescriptionItem` (unlocks
   real prescriptions for Pharmacy to dispense against).
2. **Laboratory** — `LabTest` catalog, `LabTestRequest`, `LabReport`
   (FileField for uploaded reports).
3. **Pharmacy** — `Medicine`, stock/batch tracking, `Dispense` linked to
   Prescriptions.
4. **IPD** — `Ward`, `Bed`, `Admission` linked to `Patient` + `Doctor`.
5. **Billing** — `Invoice`, `InvoiceItem`, `Payment` linked to Appointments/
   IPD/Lab/Pharmacy so totals roll up automatically.
6. **Blood Bank** — `BloodInventory`, `BloodDonor`, `BloodDonation/Request`.
7. **Notifications** — `Notification` model + Celery/cron task calling
   `send_mail()` and an SMS gateway for reminders & alerts.

Each of these apps already has its URLs, templates, and mock views in
place — you mainly need to add models, a `ModelForm`, and swap the mock
`MOCK_*` context data in `views.py` for real querysets.

---

## 🔐 Default credentials (after `seed_data`)

| Username | Password | Role |
|---|---|---|
| `admin` | `admin123` | Administrator (full access, incl. Django Admin) |

Change this password immediately in any non-local environment.

---

## 📄 License
Provided as a starting point / reference implementation — adapt freely for
your own hospital's requirements.
