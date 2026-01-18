from django.db import models
from django.contrib.gis.db import models as gis_models

class EmergencyUnit(models.Model):
    UNIT_TYPES = (
        ('AMBULANCE', 'Ambulance'),
        ('FIRE', 'Fire Truck'),
        ('POLICE', 'Police Car'),
    )
    unit_id = models.CharField(max_length=20, unique=True)
    unit_type = models.CharField(max_length=20, choices=UNIT_TYPES)
    is_available = models.BooleanField(default=True)
    current_latitude = models.FloatField()
    current_longitude = models.FloatField()

    def __str__(self):
        return f"{self.unit_type} - {self.unit_id}"

class EmergencyRequest(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('DISPATCHED', 'Dispatched'),
        ('RESOLVED', 'Resolved'),
    )
    requester_phone = models.CharField(max_length=15)
    latitude = models.FloatField()
    longitude = models.FloatField()
    assigned_unit = models.ForeignKey(EmergencyUnit, null=True, blank=True, on_delete=models.SET_NULL)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Request {self.id} - {self.status}"
