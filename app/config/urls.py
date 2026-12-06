from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse


def home(request):
    return JsonResponse({
        "app": "Deogratias Boda",
        "status": "online",
        "message": "Karibu kwenye mfumo wa Deogratias Boda!"
    })


urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),
    path("api/health/", home, name="health"),
    path("api/rides/", include("rides.urls")),
    path("api/accounts/", include("accounts.urls")),
]
