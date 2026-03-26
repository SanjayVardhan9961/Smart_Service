from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Booking
from services.models import Service, Provider


def book(request):
    """Show booking form and handle booking submission."""
    if not request.user.is_authenticated:
        return redirect('/accounts/login/')

    services  = Service.objects.all()
    providers = Provider.objects.all()

    if request.method == 'POST':
        name        = request.POST.get('name', '').strip()
        service_id  = request.POST.get('service')
        provider_id = request.POST.get('provider')

        if name and service_id and provider_id:
            Booking.objects.create(
                customer    = name,
                service_id  = service_id,
                provider_id = provider_id,
            )
            messages.success(request, f'Booking confirmed for {name}!')
        else:
            messages.error(request, 'Please fill in all fields.')

    return render(request, 'bookings/book.html', {
        'services':  services,
        'providers': providers,
    })
