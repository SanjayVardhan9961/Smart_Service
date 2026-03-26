

from django.db import models
from services.models import Service, Provider


class Booking(models.Model):
    """Represents one booking made by a customer."""
    customer = models.CharField(max_length=100)           # customer's name (free text)
    service  = models.ForeignKey(Service,  on_delete=models.CASCADE)
    provider = models.ForeignKey(Provider, on_delete=models.CASCADE)
    booked_at = models.DateTimeField(auto_now_add=True)   # timestamp auto-set on creation

    def __str__(self):
        return f"{self.customer} → {self.service.name} ({self.provider.name})"
