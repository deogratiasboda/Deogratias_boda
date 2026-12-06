from django.urls import path
from .views import (
    RideListCreateView,
    RideAcceptView,
    RideStartView,
    RideCompleteView,
    DriverLocationUpdateView,
    DriverTrackingControlView,
)

urlpatterns = [
    path("", RideListCreateView.as_view(), name="ride-list-create"),
    path("<int:ride_id>/accept/", RideAcceptView.as_view(), name="ride-accept"),
    path("<int:ride_id>/start/", RideStartView.as_view(), name="ride-start"),
    path("<int:ride_id>/complete/", RideCompleteView.as_view(), name="ride-complete"),
    path("location/update/", DriverLocationUpdateView.as_view(), name="location-update"),
    path("location/control/", DriverTrackingControlView.as_view(), name="location-control"),
]
