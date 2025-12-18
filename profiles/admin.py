from django.contrib import admin
from .models import Profile, Photo


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'avatar')


@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ('image', )
