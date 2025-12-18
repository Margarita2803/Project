from django.test import TestCase, Client
from django.urls import reverse
from users.models import CustomUser
from interactions.models import Like
import json  # Необходим для обработки JSON

class InteractionTests(TestCase):
    def setUp(self):
        """Настройка начальных условий."""
        self.client = Client()  # Объект клиента для симуляции HTTP-запросов
        self.user1 = CustomUser.objects.create(username='testuser1', password='password1')
        self.user2 = CustomUser.objects.create(username='testuser2', password='password2')

    def test_like_creation(self):
        """Проверка создания лайка"""
        response = self.client.post(reverse('add-like'), data={'from_user': self.user1.id, 'to_user': self.user2.id, 'like_type': 'like'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Like.objects.filter(from_user=self.user1, to_user=self.user2, like_type='like').exists())

    def test_dislike_creation(self):
        """Проверка создания дизлайка"""
        response = self.client.post(reverse('add-dislike'), data={'from_user': self.user1.id, 'to_user': self.user2.id, 'like_type': 'dislike'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Like.objects.filter(from_user=self.user1, to_user=self.user2, like_type='dislike').exists())

    def test_remove_like(self):
        """Удаление лайка"""
        # Сначала ставим лайк
        Like.objects.create(from_user=self.user1, to_user=self.user2, like_type='like')
        # Затем удаляем лайк
        response = self.client.delete(reverse('remove-like'), data=json.dumps({'from_user': self.user1.id, 'to_user': self.user2.id}), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Like.objects.filter(from_user=self.user1, to_user=self.user2).exists())

    def test_filter_likes(self):
        """Получение списка лайков определенного типа"""
        Like.objects.create(from_user=self.user1, to_user=self.user2, like_type='like')
        Like.objects.create(from_user=self.user2, to_user=self.user1, like_type='dislike')
        response = self.client.get(reverse('filter-likes'), data={'like_type': 'like'})
        result = json.loads(response.content.decode("utf-8"))
        first_item = result[0]
        self.assertEqual(first_item["from_user"], "testuser1")  # Проверяем первого отправителя
        self.assertEqual(first_item["to_user"], "testuser2")    # Проверяем получателя
        self.assertEqual(first_item["type"], "like")            # Проверяем тип лайка

    def test_switch_between_like_and_dislike(self):
        """Переход между лайком и дизлайком"""
        # Ставим лайк
        Like.objects.create(from_user=self.user1, to_user=self.user2, like_type='like')
        # Меняем на дизлайк
        response = self.client.put(reverse('switch-like-type'), data=json.dumps({'from_user': self.user1.id, 'to_user': self.user2.id, 'new_type': 'dislike'}), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertTrue(Like.objects.filter(from_user=self.user1, to_user=self.user2, like_type='dislike').exists())