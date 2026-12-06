from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Ride, DriverLocation
from .serializers import RideSerializer, DriverLocationSerializer


class RideListCreateView(generics.ListCreateAPIView):
    serializer_class = RideSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.role == "DRIVER":
            return Ride.objects.filter(
                status=Ride.Status.PENDING,
                driver__isnull=True
            ).order_by("-created_at")

        return Ride.objects.filter(
            customer=user
        ).order_by("-created_at")

    def perform_create(self, serializer):
        if self.request.user.role != "CUSTOMER":
            raise PermissionDenied(
                "Ni mteja pekee anayeweza kuomba safari."
            )

        serializer.save(customer=self.request.user)


class RideAcceptView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, ride_id):
        if request.user.role != "DRIVER":
            raise PermissionDenied(
                "Dereva pekee ndiye anayeweza kukubali safari."
            )

        updated = Ride.objects.filter(
            id=ride_id,
            status=Ride.Status.PENDING,
            driver__isnull=True
        ).update(
            driver=request.user,
            status=Ride.Status.ACCEPTED
        )

        if updated == 0:
            return Response(
                {"message": "Safari hii haipatikani tena."},
                status=status.HTTP_409_CONFLICT
            )

        return Response({
            "message": "Umeikubali safari!",
            "ride_id": ride_id,
            "status": "ACCEPTED"
        })
class RideStartView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, ride_id):
        updated = Ride.objects.filter(
            id=ride_id,
            driver=request.user,
            status=Ride.Status.ACCEPTED
        ).update(status=Ride.Status.ONGOING)

        if updated == 0:
            return Response(
                {"message": "Safari hii haiwezi kuanzishwa."},
                status=status.HTTP_409_CONFLICT
            )

        return Response({
            "message": "Safari imeanza!",
            "ride_id": ride_id,
            "status": "ONGOING"
        })
class RideCompleteView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, ride_id):
        updated = Ride.objects.filter(
            id=ride_id,
            driver=request.user,
            status=Ride.Status.ONGOING
        ).update(status=Ride.Status.COMPLETED)

        if updated == 0:
            return Response(
                {"message": "Safari hii haiwezi kukamilishwa."},
                status=status.HTTP_409_CONFLICT
            )

        return Response({
            "message": "Safari imekamilika!",
            "ride_id": ride_id,
            "status": "COMPLETED"
        })
class DriverLocationUpdateView(APIView):
class DriverLocationUpdateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if request.user.role != "DRIVER":
            raise PermissionDenied(
                "Dereva pekee ndiye anayeruhusiwa kutuma eneo."
            )

        location = DriverLocation.objects.filter(
            driver=request.user
        ).first()

        if not location or not location.tracking_enabled:
            return Response(
                {"message": "Washa GPS sharing kwanza."},
                status=status.HTTP_403_FORBIDDEN
            )

        serializer = DriverLocationSerializer(
            instance=location,
            data=request.data
        )

        serializer.is_valid(raise_exception=True)
        serializer.save(driver=request.user)

        return Response({
            "message": "Taarifa za GPS zimehifadhiwa.",
            "latitude": serializer.data["latitude"],
            "longitude": serializer.data["longitude"],
            "tracking_enabled": serializer.data["tracking_enabled"],
        })
class DriverTrackingControlView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if request.user.role != "DRIVER":
            raise PermissionDenied(
                "Dereva pekee ndiye anayeruhusiwa."
            )

        enabled = request.data.get("tracking_enabled")

        if not isinstance(enabled, bool):
            return Response(
                {"message": "Tuma true au false."},
                status=status.HTTP_400_BAD_REQUEST
            )

        location, created = DriverLocation.objects.get_or_create(
            driver=request.user,
            defaults={
                "latitude": 0,
                "longitude": 0,
                "tracking_enabled": enabled,
            }
        )

        if not created:
            location.tracking_enabled = enabled
            location.save()

        return Response({
            "message": "Mipangilio ya GPS imebadilishwa.",
            "tracking_enabled": location.tracking_enabled,
        })
class CustomerTrackDriverView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, ride_id):
        if request.user.role != "CUSTOMER":
            raise PermissionDenied(
                "Huduma hii ni ya mteja pekee."
            )

        ride = Ride.objects.filter(
            id=ride_id,
            customer=request.user,
            status__in=[
                Ride.Status.ACCEPTED,
                Ride.Status.ONGOING,
            ]
        ).first()

        if not ride or not ride.driver:
            return Response(
                {"message": "Hakuna dereva aliyepangiwa safari hii."},
                status=status.HTTP_404_NOT_FOUND
            )

        location = DriverLocation.objects.filter(
            driver=ride.driver,
            tracking_enabled=True
        ).first()

        if not location:
            return Response(
                {"message": "Eneo la dereva halipatikani kwa sasa."},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response({
            "ride_id": ride.id,
            "driver": ride.driver.username,
            "latitude": location.latitude,
            "longitude": location.longitude,
            "updated_at": location.updated_at,
        })
