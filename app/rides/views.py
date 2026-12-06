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
