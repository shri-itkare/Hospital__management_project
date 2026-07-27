from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, UpdateView
from django.core.paginator import Paginator
from django.db.models import Q

from .forms import LoginForm, UserRegisterForm, UserUpdateForm
from .models import User


class HMSLoginView(LoginView):
    template_name = 'accounts/login.html'
    authentication_form = LoginForm
    redirect_authenticated_user = True


def logout_view(request):
    logout(request)
    messages.info(request, 'You have been logged out successfully.')
    return redirect('accounts:login')


class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_authenticated and self.request.user.is_admin


@login_required
def profile_view(request):
    return render(request, 'accounts/profile.html', {'profile_user': request.user})


class StaffLoginListView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    """Admin: list of all system user accounts (staff logins) with search & pagination."""
    model = User
    template_name = 'accounts/user_list.html'
    context_object_name = 'users'
    paginate_by = 10

    def get_queryset(self):
        qs = User.objects.all().order_by('-date_joined')
        q = self.request.GET.get('q')
        role = self.request.GET.get('role')
        if q:
            qs = qs.filter(Q(username__icontains=q) | Q(first_name__icontains=q) |
                            Q(last_name__icontains=q) | Q(email__icontains=q))
        if role:
            qs = qs.filter(role=role)
        return qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['roles'] = User.Role.choices
        ctx['query'] = self.request.GET.get('q', '')
        ctx['selected_role'] = self.request.GET.get('role', '')
        return ctx


@login_required
def user_create(request):
    if not request.user.is_admin:
        messages.error(request, 'You do not have permission to create users.')
        return redirect('dashboard:home')
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'User account "{user.username}" created successfully.')
            return redirect('accounts:user_list')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/user_form.html', {'form': form, 'title': 'Create Staff Login'})


class UserUpdateView(LoginRequiredMixin, AdminRequiredMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = 'accounts/user_form.html'
    success_url = reverse_lazy('accounts:user_list')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['title'] = 'Update Staff Login'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, 'User updated successfully.')
        return super().form_valid(form)
