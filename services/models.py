

from django.db import models


class Provider(models.Model):
    """A service provider (e.g. an electrician, plumber, cleaner)."""
    name   = models.CharField(max_length=100)
    rating = models.FloatField(default=0.0)   # 0.0 to 5.0

    def __str__(self):
        return self.name


class Service(models.Model):
    """A service offered on the platform."""
    name     = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    rating   = models.FloatField(default=0.0)  # used by recommendation engine

    def __str__(self):
        return self.name
