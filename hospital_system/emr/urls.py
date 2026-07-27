from django.urls import path
from . import views

app_name = 'emr'

urlpatterns = [
    path('', views.emr_list, name='list'),
    path('add/', views.emr_form, name='create'),
    path('<str:pk>/', views.emr_detail, name='detail'),

    path('prescriptions/', views.prescription_list, name='prescription_list'),
    path('prescriptions/add/', views.prescription_form, name='prescription_create'),
    path('prescriptions/<str:pk>/', views.prescription_detail, name='prescription_detail'),
]
