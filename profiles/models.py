from django.db import models
from users.models import CustomUser


class Profile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    photos = models.ManyToManyField('Photo', blank=True)


class Photo(models.Model):
    image = models.ImageField(upload_to='photos/')
