from django.conf import settings
from django.db import models
from math import radians, sin, cos, sqrt, atan2

def calculate_distance_km(lat1, lon1, lat2, lon2):
    earth_radius = 6371

    lat1 = radians(float(lat1))
    lon1 = radians(float(lon1))
    lat2 = radians(float(lat2))
    lon2 = radians(float(lon2))

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return round(earth_radius * c, 2)

class Ride(models.Model):

    class Status(models.TextChoices):
        PENDING = "PENDING", "Inasubiri dereva"
        ACCEPTED = "ACCEPTED", "Imekubaliwa"
        ONGOING = "ONGOING", "Safari inaendelea"
        COMPLETED = "COMPLETED", "Imekamilika"
        CANCELLED = "CANCELLED", "Imefutwa"

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="customer_rides"
    )

    driver = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="driver_rides"
    )

    pickup_location = models.CharField(max_length=255)
    destination = models.CharField(max_length=255)

    pickup_latitude = models.DecimalField(
        max_digits=10, decimal_places=7, null=True, blank=True
    )
    pickup_longitude = models.DecimalField(
        max_digits=10, decimal_places=7, null=True, blank=True
    )

    destination_latitude = models.DecimalField(
        max_digits=10, decimal_places=7, null=True, blank=True
    )
    destination_longitude = models.DecimalField(
        max_digits=10, decimal_places=7, null=True, blank=True
    ) 
    distance_km = models.DecimalField(
        max_digits=8, decimal_places=2, default=0
    )

    FARE_PER_KM = 1500

    fare_tzs = models.PositiveIntegerField(default=0)

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

        def save(self, *args, **kwargs):
        coordinates_exist = (
            self.pickup_latitude is not None
            and self.pickup_longitude is not None
            and self.destination_latitude is not None
            and self.destination_longitude is not None
        )

        if coordinates_exist:
            distance = calculate_distance_km(
                self.pickup_latitude,
                self.pickup_longitude,
                self.destination_latitude,
                self.destination_longitude
            )

            self.distance_km = distance
            self.fare_tzs = round(distance * self.FARE_PER_KM)

        super().save(*args, **kwargs)

    def __str__(self):
        return f"Safari #{self.id} - {self.status}"
class DriverLocation(models.Model):
    driver = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="location"
    )

    latitude = models.DecimalField(
        max_digits=10,
        decimal_places=7
    )

    longitude = models.DecimalField(
        max_digits=10,
        decimal_places=7
    )

    tracking_enabled = models.BooleanField(default=False)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Eneo la dereva: {self.driver.username}"
