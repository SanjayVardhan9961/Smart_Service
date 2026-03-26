"""
Complaints URL patterns
  /complaints/ → complaint view (file a complaint)
"""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.complaint, name='complaint'),
]
