from django.urls import path
from .views import (
    add_dislike,
    add_like,
    disliked_users_list,
    filter_likes,
    liked_users_list,
    profile_likes_history,
    recommended_users,
    remove_like,
    send_invitation,
    switch_like_type,
    view_history)


urlpatterns = [
    path('recommended/', recommended_users, name='recommended-users'),
    path('view-history/', view_history, name='view-history'),
    path('liked-users/', liked_users_list, name='liked-users-list'),
    path('disliked-users/', disliked_users_list, name='disliked-users-list'),
    path('<str:username>/likes-history/', profile_likes_history, name='profile-likes-history'),
    path('<str:username>/invite/', send_invitation, name='send-invitation'),

    path('add-like/', add_like, name='add-like'),
    path('add-dislike/', add_dislike, name='add-dislike'),
    path('remove-like/', remove_like, name='remove-like'),
    path('filter-likes/', filter_likes, name='filter-likes'),
    path('switch-like-type/', switch_like_type, name='switch-like-type'),
]
