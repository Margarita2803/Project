import json
from users.models import CustomUser
from .models import ViewHistory, Like
from .utils import find_matches
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt



@login_required
def recommended_users(request):
    current_user = request.user
    partners = find_matches(current_user)
    context = {'partners': partners}
    return render(request, 'recommended.html', context)


@login_required
def view_history(request):
    start_date = request.GET.get('start_date')
    end_date = request.GET.get('end_date')
    queryset = ViewHistory.objects.filter(viewer=request.user)
    if start_date:
        queryset = queryset.filter(date_viewed__gte=start_date)
    if end_date:
        queryset = queryset.filter(date_viewed__lte=end_date)
    history = queryset.order_by('-date_viewed')
    context = {'history': history}
    return render(request, 'view_history.html', context)


@login_required
def liked_users_list(request):
    likes = Like.objects.filter(from_user=request.user, like_type='like').select_related('to_user')
    context = {
        'liked_users': likes,
    }
    return render(request, 'liked_users.html', context)


@login_required
def disliked_users_list(request):
    dislikes = Like.objects.filter(from_user=request.user, like_type='dislike').select_related('to_user')
    context = {
        'disliked_users': dislikes,
    }
    return render(request, 'disliked_users.html', context)


@login_required
def profile_likes_history(request, username):
    target_user = get_object_or_404(CustomUser, username=username)
    likes = Like.objects.filter(to_user=target_user).select_related('from_user')
    context = {
        'target_user': target_user,
        'likes': likes,
    }
    return render(request, 'profile_likes_history.html', context)


@login_required
def send_invitation(request, username):
    recipient = get_object_or_404(CustomUser, username=username)
    if request.method == 'POST':
        form = InvitationForm(request.POST)
        if form.is_valid():
            invitation = form.save(commit=False)
            invitation.sender = request.user
            invitation.receiver = recipient
            invitation.save()
            messages.success(request, f'Приглашение успешно отправлено {recipient.username}')
            return redirect('home')
    else:
        form = InvitationForm()
    return render(request, 'send_invitation.html', {'form': form})


@csrf_exempt
def add_like(request):
    if request.method == 'POST':
        from_user_id = int(request.POST.get('from_user'))
        to_user_id = int(request.POST.get('to_user'))
        from_user = CustomUser.objects.get(pk=from_user_id)
        to_user = CustomUser.objects.get(pk=to_user_id)
        Like.objects.create(from_user=from_user, to_user=to_user, like_type='like')
        return JsonResponse({'message': 'Лайк поставлен'}, status=200)
    return JsonResponse({'message': 'Только POST-запросы разрешены'}, status=405)


@csrf_exempt
def add_dislike(request):
    if request.method == 'POST':
        from_user_id = int(request.POST.get('from_user'))
        to_user_id = int(request.POST.get('to_user'))
        from_user = CustomUser.objects.get(pk=from_user_id)
        to_user = CustomUser.objects.get(pk=to_user_id)
        Like.objects.create(from_user=from_user, to_user=to_user, like_type='dislike')
        return JsonResponse({'message': 'Дизлайк поставлен'}, status=200)
    return JsonResponse({'message': 'Только POST-запросы разрешены'}, status=405)


@csrf_exempt
def remove_like(request):
    if request.method == 'DELETE':
        # Извлекаем данные из тела запроса
        body_unicode = request.body.decode('utf-8')
        body = json.loads(body_unicode)
        from_user_id = int(body.get('from_user'))
        to_user_id = int(body.get('to_user'))
        try:
            like = Like.objects.get(from_user_id=from_user_id, to_user_id=to_user_id)
            like.delete()
            return JsonResponse({'message': 'Лайк удалён'}, status=200)
        except Like.DoesNotExist:
            return JsonResponse({'message': 'Лайк не найден'}, status=404)
    return JsonResponse({'message': 'Только DELETE-запросы разрешены'}, status=405)


@csrf_exempt
def filter_likes(request):
    if request.method == 'GET':
        like_type = request.GET.get('like_type')
        filtered_likes = Like.objects.filter(like_type=like_type)
        result = []
        for like in filtered_likes:
            result.append({
                'from_user': like.from_user.username,
                'to_user': like.to_user.username,
                'type': like.like_type
            })
        return JsonResponse(result, safe=False)
    return JsonResponse({'message': 'Только GET-запросы разрешены'}, status=405)


@csrf_exempt
def switch_like_type(request):
    if request.method == 'PUT':
        # Извлекаем данные из тела запроса
        body_unicode = request.body.decode('utf-8')
        body = json.loads(body_unicode)
        from_user_id = int(body.get('from_user'))
        to_user_id = int(body.get('to_user'))
        new_type = body.get('new_type')
        try:
            like = Like.objects.get(from_user_id=from_user_id, to_user_id=to_user_id)
            like.like_type = new_type
            like.save()
            return JsonResponse({'message': 'Тип лайка обновлён'}, status=200)
        except Like.DoesNotExist:
            return JsonResponse({'message': 'Лайк не найден'}, status=404)
    return JsonResponse({'message': 'Только PUT-запросы разрешены'}, status=405)
