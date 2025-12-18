from rest_framework import serializers
from users.models import CustomUser


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = (
            'username', 'email', 'first_name', 'last_name', 'age', 'city', 'gender', 'hobbies', 'likes_count', 'privacy_settings'
        )
