from django.urls import path
from . import views

app_name = 'pharmacy'

urlpatterns = [
    path('', views.medicine_list, name='list'),
    path('add/', views.medicine_form, name='create'),
    path('dispense/', views.dispense_form, name='dispense'),
    path('<str:pk>/', views.medicine_detail, name='detail'),
]
