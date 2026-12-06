from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ("Taarifa za Deogratias Boda", {
            "fields": ("role", "phone_number", "is_available")
        }),
    )

    list_display = (
        "username",
        "phone_number",
        "role",
        "is_available",
        "is_staff",
    )

    list_filter = ("role", "is_available")
