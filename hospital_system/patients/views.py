from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Patient
from .forms import PatientForm


class PatientListView(LoginRequiredMixin, ListView):
    model = Patient
    template_name = 'patients/patient_list.html'
    context_object_name = 'patients'
    paginate_by = 10

    def get_queryset(self):
        qs = Patient.objects.all()
        q = self.request.GET.get('q')
        gender = self.request.GET.get('gender')
        blood_group = self.request.GET.get('blood_group')
        status = self.request.GET.get('status')

        if q:
            qs = qs.filter(
                Q(first_name__icontains=q) | Q(last_name__icontains=q) |
                Q(patient_id__icontains=q) | Q(phone_number__icontains=q) |
                Q(email__icontains=q)
            )
        if gender:
            qs = qs.filter(gender=gender)
        if blood_group:
            qs = qs.filter(blood_group=blood_group)
        if status == 'active':
            qs = qs.filter(is_active=True)
        elif status == 'inactive':
            qs = qs.filter(is_active=False)
        return qs.order_by('-registered_on')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['query'] = self.request.GET.get('q', '')
        ctx['genders'] = Patient.Gender.choices
        ctx['blood_groups'] = Patient.BloodGroup.choices
        ctx['selected_gender'] = self.request.GET.get('gender', '')
        ctx['selected_blood_group'] = self.request.GET.get('blood_group', '')
        ctx['selected_status'] = self.request.GET.get('status', '')
        ctx['total_count'] = Patient.objects.count()
        return ctx


class PatientDetailView(LoginRequiredMixin, DetailView):
    model = Patient
    template_name = 'patients/patient_detail.html'
    context_object_name = 'patient'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        patient = self.object
        # Cross-module info (appointments backend exists; others are placeholders for now)
        try:
            from appointments.models import Appointment
            ctx['appointments'] = Appointment.objects.filter(patient=patient).order_by('-appointment_date')[:5]
        except Exception:
            ctx['appointments'] = []
        return ctx


class PatientCreateView(LoginRequiredMixin, CreateView):
    model = Patient
    form_class = PatientForm
    template_name = 'patients/patient_form.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = 'Register New Patient'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, f'Patient "{form.instance.full_name}" registered successfully.')
        return super().form_valid(form)


class PatientUpdateView(LoginRequiredMixin, UpdateView):
    model = Patient
    form_class = PatientForm
    template_name = 'patients/patient_form.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = f'Edit Patient - {self.object.full_name}'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, 'Patient details updated successfully.')
        return super().form_valid(form)


class PatientDeleteView(LoginRequiredMixin, DeleteView):
    model = Patient
    template_name = 'patients/patient_confirm_delete.html'
    success_url = reverse_lazy('patients:list')

    def form_valid(self, form):
        messages.success(self.request, 'Patient record deleted.')
        return super().form_valid(form)
