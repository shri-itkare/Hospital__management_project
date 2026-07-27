from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import Doctor, Department
from .forms import DoctorForm, DepartmentForm


class DoctorListView(LoginRequiredMixin, ListView):
    model = Doctor
    template_name = 'doctors/doctor_list.html'
    context_object_name = 'doctors'
    paginate_by = 10

    def get_queryset(self):
        qs = Doctor.objects.select_related('department').all()
        q = self.request.GET.get('q')
        department = self.request.GET.get('department')
        availability = self.request.GET.get('availability')

        if q:
            qs = qs.filter(Q(first_name__icontains=q) | Q(last_name__icontains=q) |
                            Q(specialization__icontains=q) | Q(doctor_id__icontains=q))
        if department:
            qs = qs.filter(department_id=department)
        if availability:
            qs = qs.filter(availability_status=availability)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['departments'] = Department.objects.all()
        ctx['query'] = self.request.GET.get('q', '')
        ctx['selected_department'] = self.request.GET.get('department', '')
        ctx['selected_availability'] = self.request.GET.get('availability', '')
        ctx['availability_choices'] = Doctor.Availability.choices
        return ctx


class DoctorDetailView(LoginRequiredMixin, DetailView):
    model = Doctor
    template_name = 'doctors/doctor_detail.html'
    context_object_name = 'doctor'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        try:
            from appointments.models import Appointment
            ctx['appointments'] = Appointment.objects.filter(doctor=self.object).order_by('-appointment_date')[:10]
        except Exception:
            ctx['appointments'] = []
        return ctx


class DoctorCreateView(LoginRequiredMixin, CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctors/doctor_form.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = 'Add New Doctor'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, f'{form.instance.full_name} added successfully.')
        return super().form_valid(form)


class DoctorUpdateView(LoginRequiredMixin, UpdateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'doctors/doctor_form.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = f'Edit {self.object.full_name}'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, 'Doctor details updated successfully.')
        return super().form_valid(form)


class DoctorDeleteView(LoginRequiredMixin, DeleteView):
    model = Doctor
    template_name = 'doctors/doctor_confirm_delete.html'
    success_url = reverse_lazy('doctors:list')

    def form_valid(self, form):
        messages.success(self.request, 'Doctor record deleted.')
        return super().form_valid(form)


class DepartmentListView(LoginRequiredMixin, ListView):
    model = Department
    template_name = 'doctors/department_list.html'
    context_object_name = 'departments'
    paginate_by = 10


class DepartmentCreateView(LoginRequiredMixin, CreateView):
    model = Department
    form_class = DepartmentForm
    template_name = 'doctors/department_form.html'
    success_url = reverse_lazy('doctors:department_list')

    def form_valid(self, form):
        messages.success(self.request, 'Department added successfully.')
        return super().form_valid(form)


class DepartmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Department
    form_class = DepartmentForm
    template_name = 'doctors/department_form.html'
    success_url = reverse_lazy('doctors:department_list')

    def form_valid(self, form):
        messages.success(self.request, 'Department updated successfully.')
        return super().form_valid(form)


class DepartmentDeleteView(LoginRequiredMixin, DeleteView):
    model = Department
    template_name = 'doctors/department_confirm_delete.html'
    success_url = reverse_lazy('doctors:department_list')
