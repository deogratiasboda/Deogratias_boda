from django.urls import path
from .views import RideListCreateView, RideAcceptView

urlpatterns = [
    path("", RideListCreateView.as_view(), name="ride-list-create"),
    path("<int:ride_id>/accept/", RideAcceptView.as_view(), name="ride-accept"),
]
