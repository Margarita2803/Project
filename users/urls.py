from django.urls import path
from users.views import RandomProfileView


urlpatterns = [
    path('random-profile/', RandomProfileView.as_view(), name='random-profile'),
]
