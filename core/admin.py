from django.contrib import admin
from core.models import CustomUser
from django.contrib.auth.admin import UserAdmin

# Register your models here.

class CustomUserAdmin(UserAdmin):
    model=CustomUser
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": (
                "username", "email", "first_name", "last_name",
                "password1", "password2", "city", "state", "address", "phone",
                "is_active", "is_staff"
            ),
        }),
    )

admin.site.register(CustomUser,CustomUserAdmin)