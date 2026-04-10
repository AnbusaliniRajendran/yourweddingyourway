from django.db import models
from django.contrib.auth.models import User

class Service(models.Model):
    SERVICE_TYPES = [
        ('catering', 'Catering'),
        ('makeup', 'Makeup'),
        ('photography', 'Photography'),
        ('decoration', 'Decoration'),
    ]
    service_type = models.CharField(max_length=50, choices=SERVICE_TYPES)
    name = models.CharField(max_length=200)
    description = models.TextField()
    price_range = models.CharField(max_length=100)
    vendor = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.service_type} - {self.name}"
