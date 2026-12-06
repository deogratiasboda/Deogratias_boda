from rest_framework import serializers
from .models import Ride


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
