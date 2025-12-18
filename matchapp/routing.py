from channels.routing import ProtocolTypeRouter, URLRouter
from django.urls import re_path
from chats.consumers import ChatConsumer
from channels.auth import AuthMiddlewareStack


application = ProtocolTypeRouter({
    'websocket': AuthMiddlewareStack(URLRouter([
        re_path(r'^ws/chat/(?P<room_id>\\w+)/$', ChatConsumer.as_asgi()),
    ])),
})
