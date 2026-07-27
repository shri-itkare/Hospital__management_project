from django.urls import path
from . import views

app_name = 'doctors'

urlpatterns = [
    path('', views.DoctorListView.as_view(), name='list'),
    path('add/', views.DoctorCreateView.as_view(), name='create'),
    path('<int:pk>/', views.DoctorDetailView.as_view(), name='detail'),
    path('<int:pk>/edit/', views.DoctorUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', views.DoctorDeleteView.as_view(), name='delete'),

    path('departments/', views.DepartmentListView.as_view(), name='department_list'),
    path('departments/add/', views.DepartmentCreateView.as_view(), name='department_create'),
    path('departments/<int:pk>/edit/', views.DepartmentUpdateView.as_view(), name='department_update'),
    path('departments/<int:pk>/delete/', views.DepartmentDeleteView.as_view(), name='department_delete'),
]
