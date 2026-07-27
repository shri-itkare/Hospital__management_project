from django.urls import path
from . import views

app_name = 'billing'

urlpatterns = [
    path('', views.invoice_list, name='list'),
    path('add/', views.invoice_form, name='create'),
    path('<str:pk>/', views.invoice_detail, name='detail'),
]
