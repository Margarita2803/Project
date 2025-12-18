from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    first_name = models.CharField(max_length=150, verbose_name='Имя')
    last_name = models.CharField(max_length=150, verbose_name='Фамилия')
    age = models.PositiveIntegerField(null=True, blank=True, verbose_name='Возраст')
    city = models.CharField(max_length=100, null=True, blank=True, verbose_name='Город')
    gender = models.CharField(max_length=10, choices=(('male', 'Мужской'), ('female', 'Женский')), default='male', verbose_name='Пол')
    hobbies = models.TextField(verbose_name='Хобби', blank=True)
    likes_count = models.IntegerField(default=0, verbose_name='Количество лайков')
    privacy_settings = models.BooleanField(default=False, verbose_name='Приватность')
