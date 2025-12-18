from django.contrib import admin
from users.models import CustomUser


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'age', 'city', 'gender', 'likes_count', 'privacy_settings')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    list_filter = ('gender', 'privacy_settings')
