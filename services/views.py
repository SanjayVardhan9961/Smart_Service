"""
Services Views
===============
services → Lists all services + shows top 3 AI-recommended services.
           Requires user to be logged in.
"""

from django.shortcuts import render, redirect
from .models import Service
from .recommendation import recommend


def services(request):
    """
    Show all services and highlight the top 3 recommended ones.
    Redirects to login if user is not authenticated.
    """
    if not request.user.is_authenticated:
        return redirect('/accounts/login/')

    all_services = list(Service.objects.all())
    recommended  = recommend(all_services)   # top 3 by rating

    return render(request, 'services/services.html', {
        'services':    all_services,
        'recommended': recommended,
    })