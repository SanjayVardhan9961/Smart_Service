"""
Analytics Views
dashboard → Shows platform stats: total users, services, bookings, complaints.
            Passes numbers as JSON for Chart.js to render a bar chart.
            Staff/superuser only.
"""

import json
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from bookings.models import Booking
from complaints.models import Complaint
from services.models import Service


def dashboard(request):
    """Admin analytics dashboard. Shows live counts from the database."""
    if not request.user.is_authenticated:
        return redirect('/accounts/login/')

    # Gather live counts from every app's database tables
    total_users      = User.objects.count()
    total_services   = Service.objects.count()
    total_bookings   = Booking.objects.count()
    total_complaints = Complaint.objects.count()

    # Complaint sentiment breakdown
    negative = Complaint.objects.filter(sentiment='Negative').count()
    positive = Complaint.objects.filter(sentiment='Positive').count()
    neutral  = Complaint.objects.filter(sentiment='Neutral').count()

    # Pass chart data as JSON strings so Chart.js can read them in the template
    chart_labels = json.dumps(['Users', 'Services', 'Bookings', 'Complaints'])
    chart_data   = json.dumps([total_users, total_services, total_bookings, total_complaints])

    sentiment_labels = json.dumps(['Negative', 'Positive', 'Neutral'])
    sentiment_data   = json.dumps([negative, positive, neutral])

    return render(request, 'analytics/dashboard.html', {
        'users':            total_users,
        'services':         total_services,
        'bookings':         total_bookings,
        'complaints':       total_complaints,
        'chart_labels':     chart_labels,
        'chart_data':       chart_data,
        'sentiment_labels': sentiment_labels,
        'sentiment_data':   sentiment_data,
    })
