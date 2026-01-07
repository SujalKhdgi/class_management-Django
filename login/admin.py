from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django import forms

from .models import Profile


# 🔹 Custom add user form (no password required)
class UserCreationFormWithoutPassword(forms.ModelForm):
    class Meta:
        model = User
        fields = ("username",)


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    extra = 0


class CustomUserAdmin(BaseUserAdmin):
    add_form = UserCreationFormWithoutPassword
    inlines = (ProfileInline,)

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("username",),
        }),
    )

    def save_model(self, request, obj, form, change):
        if not change:
            # username = password on first creation
            obj.set_password(obj.username)
        super().save_model(request, obj, form, change)


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)
