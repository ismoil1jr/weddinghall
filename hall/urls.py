"""
Grand Saxovat Restaurant - URL Configuration
"""

from django.urls import path
from . import views

app_name = 'saxovat'

urlpatterns = [
    # Bosh sahifa
    path('', views.home, name='home'),
    
    # Bron qilish API
    path('api/booking/', views.submit_booking, name='submit_booking'),
]
