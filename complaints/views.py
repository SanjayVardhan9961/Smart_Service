"""
Complaints Views

complaint → GET:  shows complaint form
            POST: runs NLP on the text, saves complaint with sentiment, shows result
"""

from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Complaint
from .nlp import sentiment


def complaint(request):
    """Handle complaint submission with automatic NLP sentiment analysis."""
    if not request.user.is_authenticated:
        return redirect('/accounts/login/')

    result = None   # will hold the sentiment after POST

    if request.method == 'POST':
        text = request.POST.get('text', '').strip()

        if text:
            # Run NLP analysis — this is the AI part
            detected_sentiment = sentiment(text)

            # Save the complaint along with the auto-detected sentiment
            Complaint.objects.create(text=text, sentiment=detected_sentiment)

            result = detected_sentiment   # pass to template to show feedback
            messages.success(request, f'Complaint filed. Sentiment detected: {detected_sentiment}')
        else:
            messages.error(request, 'Please enter complaint text.')

    return render(request, 'complaints/complaint.html', {'result': result})
