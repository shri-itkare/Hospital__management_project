from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Appointment
from .forms import AppointmentForm
from doctors.models import Doctor


class AppointmentListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'appointments/appointment_list.html'
    context_object_name = 'appointments'
    paginate_by = 10

    def get_queryset(self):
        qs = Appointment.objects.select_related('patient', 'doctor').all()
        q = self.request.GET.get('q')
        status = self.request.GET.get('status')
        doctor = self.request.GET.get('doctor')
        date = self.request.GET.get('date')

        if q:
            qs = qs.filter(Q(appointment_number__icontains=q) |
                            Q(patient__first_name__icontains=q) |
                            Q(patient__last_name__icontains=q) |
                            Q(doctor__first_name__icontains=q) |
                            Q(doctor__last_name__icontains=q))
        if status:
            qs = qs.filter(status=status)
        if doctor:
            qs = qs.filter(doctor_id=doctor)
        if date:
            qs = qs.filter(appointment_date=date)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['statuses'] = Appointment.Status.choices
        ctx['doctors'] = Doctor.objects.filter(is_active=True)
        ctx['query'] = self.request.GET.get('q', '')
        ctx['selected_status'] = self.request.GET.get('status', '')
        ctx['selected_doctor'] = self.request.GET.get('doctor', '')
        ctx['selected_date'] = self.request.GET.get('date', '')
        ctx['today'] = timezone.now().date()
        return ctx


class AppointmentDetailView(LoginRequiredMixin, DetailView):
    model = Appointment
    template_name = 'appointments/appointment_detail.html'
    context_object_name = 'appointment'


class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/appointment_form.html'

    def get_initial(self):
        initial = super().get_initial()
        patient_id = self.request.GET.get('patient')
        if patient_id:
            initial['patient'] = patient_id
        return initial

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = 'Book New Appointment (OPD)'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, 'Appointment booked successfully.')
        return super().form_valid(form)


class AppointmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/appointment_form.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = f'Edit Appointment {self.object.appointment_number}'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, 'Appointment updated successfully.')
        return super().form_valid(form)


class AppointmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'appointments/appointment_confirm_delete.html'
    success_url = reverse_lazy('appointments:list')

    def form_valid(self, form):
        messages.success(self.request, 'Appointment cancelled/deleted.')
        return super().form_valid(form)
