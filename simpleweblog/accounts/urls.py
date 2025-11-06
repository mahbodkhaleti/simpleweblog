from django.urls import path
from . import views

urlpatterns = [
    path('', views.register, name='accounts_index'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
]