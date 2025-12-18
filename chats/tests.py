from django.test import TestCase
from chats.models import Message
from users.models import CustomUser


class MessageModelTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        # Создаём пользователя
        cls.user = CustomUser.objects.create(username='testuser', email='test@example.com', password='testpass')

        # Создаём сообщение с валидным пользователем
        cls.message = Message.objects.create(sender=cls.user, content="Hello World!")

    def test_message_content(self):
        """Проверка содержания сообщения"""
        msg = Message.objects.get(id=self.message.id)
        expected_content = "Hello World!"
        self.assertEqual(expected_content, msg.content)

    def test_sender_field(self):
        """Проверка правильного сохранения отправителя"""
        msg = Message.objects.get(id=self.message.id)
        self.assertEqual(msg.sender, self.user)
