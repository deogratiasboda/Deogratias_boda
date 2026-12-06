from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .models import Ride
from .serializers import RideSerializer


class RideListCreateView(generics.ListCreateAPIView):
    serializer_class = RideSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Ride.objects.filter(
            customer=self.request.user
        ).order_by("-created_at")

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)
