from rest_framework import serializers
from .models import Ride, DriverLocation


class RideSerializer(serializers.ModelSerializer):

    class Meta:
        model = Ride
        fields = [
            "id",
            "pickup_location",
            "destination",
            "pickup_latitude",
            "pickup_longitude",
            "destination_latitude",
            "destination_longitude",
            "distance_km",
            "fare_tzs",
            "status",
            "created_at",
        ]
        read_only_fields = [
            "id",
            "distance_km",
            "fare_tzs",
            "status",
            "created_at",
        ]


class DriverLocationSerializer(serializers.ModelSerializer):

    class Meta:
        model = DriverLocation
        fields = [
            "latitude",
            "longitude",
            "tracking_enabled",
            "updated_at",
        ]
        read_only_fields = ["updated_at", "tracking_enabled"]
