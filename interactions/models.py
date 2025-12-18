from datetime import datetime
from django.db import models
from users.models import CustomUser


class Like(models.Model):
    LIKE_CHOICES = (
        ('like', 'Нравится'),
        ('dislike', 'Не нравится'),
    )
    from_user = models.ForeignKey(CustomUser, related_name='likes_sent', on_delete=models.CASCADE)
    to_user = models.ForeignKey(CustomUser, related_name='likes_received', on_delete=models.CASCADE)
    like_type = models.CharField(max_length=10, choices=LIKE_CHOICES, default='like')
    created_at = models.DateTimeField(auto_now_add=True)


class Match(models.Model):
    user1 = models.ForeignKey(CustomUser, related_name='matches_1', on_delete=models.CASCADE)
    user2 = models.ForeignKey(CustomUser, related_name='matches_2', on_delete=models.CASCADE)
    matched_at = models.DateTimeField(auto_now_add=True)


class ViewHistory(models.Model):
    viewer = models.ForeignKey(CustomUser, related_name='viewed_profiles', on_delete=models.CASCADE)
    viewed_user = models.ForeignKey(CustomUser, related_name='viewer_profiles', on_delete=models.CASCADE)
    date_viewed = models.DateTimeField(default=datetime.now)


class Invitation(models.Model):
    sender = models.ForeignKey(CustomUser, related_name='invitations_sent', on_delete=models.CASCADE)
    receiver = models.ForeignKey(CustomUser, related_name='invitations_received', on_delete=models.CASCADE)
    message = models.TextField(blank=True)
    sent_at = models.DateTimeField(auto_now_add=True)
    accepted = models.BooleanField(null=True, blank=True)
