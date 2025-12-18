import json
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async
from .models import Message
from django.contrib.auth.models import AnonymousUser


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        room_id = self.scope['url_route']['kwargs'].get('room_id')
        if not room_id:
            await self.close()
        else:
            self.room_group_name = f'chat_{room_id}'
            await self.channel_layer.group_add(
                self.room_group_name,
                self.channel_name)
            await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name)

    async def receive(self, text_data):
        try:
            text_data_json = json.loads(text_data)
            message_text = text_data_json.get('message')
            current_user = self.scope.get('user', None)
            if isinstance(current_user, AnonymousUser):
                raise ValueError("Anonymous users cannot send messages.")
            new_message = await sync_to_async(Message.objects.create)(
                sender=current_user,
                content=message_text
            )
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type': 'chat_message',
                    'id': str(new_message.id),
                    'sender': current_user.username,
                    'message': message_text,
                    'timestamp': new_message.timestamp.isoformat()
                }
            )
        except Exception as e:
            await self.send(json.dumps({'error': str(e)}))

    async def chat_message(self, event):
        await self.send(text_data=json.dumps(event))
