from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView

from .models import StaffMember
from .forms import StaffForm


class StaffListView(LoginRequiredMixin, ListView):
    model = StaffMember
    template_name = 'staff/staff_list.html'
    context_object_name = 'staff_members'
    paginate_by = 10

    def get_queryset(self):
        qs = StaffMember.objects.select_related('department').all()
        q = self.request.GET.get('q')
        designation = self.request.GET.get('designation')
        if q:
            qs = qs.filter(Q(first_name__icontains=q) | Q(last_name__icontains=q) |
                            Q(staff_id__icontains=q) | Q(phone_number__icontains=q))
        if designation:
            qs = qs.filter(designation=designation)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['designations'] = StaffMember.Designation.choices
        ctx['query'] = self.request.GET.get('q', '')
        ctx['selected_designation'] = self.request.GET.get('designation', '')
        return ctx


class StaffDetailView(LoginRequiredMixin, DetailView):
    model = StaffMember
    template_name = 'staff/staff_detail.html'
    context_object_name = 'staff_member'


class StaffCreateView(LoginRequiredMixin, CreateView):
    model = StaffMember
    form_class = StaffForm
    template_name = 'staff/staff_form.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = 'Add Staff Member'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, f'{form.instance.full_name} added to staff.')
        return super().form_valid(form)


class StaffUpdateView(LoginRequiredMixin, UpdateView):
    model = StaffMember
    form_class = StaffForm
    template_name = 'staff/staff_form.html'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = f'Edit {self.object.full_name}'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, 'Staff details updated successfully.')
        return super().form_valid(form)


class StaffDeleteView(LoginRequiredMixin, DeleteView):
    model = StaffMember
    template_name = 'staff/staff_confirm_delete.html'
    success_url = reverse_lazy('staff:list')

    def form_valid(self, form):
        messages.success(self.request, 'Staff record deleted.')
        return super().form_valid(form)
