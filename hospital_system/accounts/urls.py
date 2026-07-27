from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.HMSLoginView.as_view(), name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('users/', views.StaffLoginListView.as_view(), name='user_list'),
    path('users/create/', views.user_create, name='user_create'),
    path('users/<int:pk>/edit/', views.UserUpdateView.as_view(), name='user_edit'),
]
