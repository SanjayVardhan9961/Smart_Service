from django.contrib import admin
from .models import Provider, Service

# Register both models so you can add/edit them at /admin/
admin.site.register(Provider)
admin.site.register(Service)
