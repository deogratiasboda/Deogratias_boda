from django.contrib import admin
from .models import Ride, DriverLocation


@admin.register(Ride)
class RideAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "customer",
        "driver",
        "pickup_location",
        "destination",
        "fare_tzs",
        "status",
        "created_at",
    )

    list_filter = ("status", "created_at")
    search_fields = (
        "pickup_location",
        "destination",
        "customer__username",
    )


@admin.register(DriverLocation)
class DriverLocationAdmin(admin.ModelAdmin):
    list_display = (
        "driver",
        "latitude",
        "longitude",
        "tracking_enabled",
        "updated_at",
    )

    list_filter = ("tracking_enabled",)
