from django.urls import path
from . import views

app_name = 'bloodbank'

urlpatterns = [
    path('', views.inventory_list, name='inventory'),
    path('donors/', views.donor_list, name='donor_list'),
    path('donors/add/', views.donor_form, name='donor_create'),
    path('request/', views.request_form, name='request_create'),
]
