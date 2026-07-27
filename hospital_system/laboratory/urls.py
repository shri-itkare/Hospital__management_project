from django.urls import path
from . import views

app_name = 'laboratory'

urlpatterns = [
    path('', views.lab_test_list, name='list'),
    path('add/', views.lab_test_form, name='create'),
    path('catalog/', views.lab_catalog, name='catalog'),
    path('<str:pk>/', views.lab_test_detail, name='detail'),
]
