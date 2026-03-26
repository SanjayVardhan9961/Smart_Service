"""
Services URL patterns
  /services/ → services view (list + recommendations)
"""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.services, name='services'),
]
