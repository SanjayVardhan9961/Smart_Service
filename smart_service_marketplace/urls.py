"""
Root URL Configuration
=======================
This file connects every app's urls.py to a URL prefix.

URL Map:
  /             → redirects to /services/
  /accounts/    → accounts.urls  (register, login, logout)
  /services/    → services.urls  (list all services + recommendations)
  /bookings/    → bookings.urls  (book a service)
  /complaints/  → complaints.urls (file a complaint with NLP analysis)
  /analytics/   → analytics.urls  (admin dashboard with stats)
  /admin/       → Django admin panel
"""

from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    # Home → redirect to services list
    path('', lambda request: redirect('/services/')),

    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('services/', include('services.urls')),
    path('bookings/', include('bookings.urls')),
    path('complaints/', include('complaints.urls')),
    path('analytics/', include('analytics.urls')),
]
