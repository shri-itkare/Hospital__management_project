from django.urls import path
from . import views

app_name = 'ipd'

urlpatterns = [
    path('', views.admission_list, name='list'),
    path('wards/', views.ward_bed_status, name='wards'),
    path('add/', views.admission_form, name='create'),
    path('<str:pk>/', views.admission_detail, name='detail'),
]
