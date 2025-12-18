from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from django.shortcuts import redirect

router = DefaultRouter()

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api-auth/', include('rest_framework.urls')),
    path('users/', include('users.urls')),
    path('profiles/', include('profiles.urls')),
    path('interactions/', include('interactions.urls')),
    path('api/v1/chats/', include('chats.urls')),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='docs'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('', lambda req: redirect('/swagger/')),  # Перенаправление на Swagger UI
]
