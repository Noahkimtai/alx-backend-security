from django.db import models
from django.utils import timezone


class RequestLog(models.Model):
    ip_address = models.CharField(max_length=100, null=False)
    timestamp = models.DateTimeField(default=timezone.now)
    path = models.CharField(max_length=100, null=False)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
