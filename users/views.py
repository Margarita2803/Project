from rest_framework.views import APIView
from rest_framework.response import Response
from users.models import CustomUser
from users.serializers import UserSerializer


class RandomProfileView(APIView):
    def get(self, request):
        random_profile = CustomUser.objects.order_by('?').first()
        if not random_profile:
            return Response({'detail': 'Нет активных пользователей'}, status=404)

        serializer = UserSerializer(random_profile)
        return Response(serializer.data)
