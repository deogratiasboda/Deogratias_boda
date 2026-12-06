from django.urls import path
from .views import RideListCreateView

urlpatterns = [
    path("", RideListCreateView.as_view(), name="ride-list-create"),
]
