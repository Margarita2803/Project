from rest_framework import serializers
from .models import Profile, Photo


class PhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Photo
        fields = '__all__'


class ProfileSerializer(serializers.ModelSerializer):
    photos = PhotoSerializer(many=True, read_only=True)

    class Meta:
        model = Profile
        fields = ('id', 'user', 'avatar', 'photos')
