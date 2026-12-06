from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import PermissionDenied

from .models import Ride
from .serializers import RideSerializer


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
