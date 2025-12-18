from django.shortcuts import render


def index(request):
    """Отображение главной страницы чата"""
    return render(request, 'chats/index.html')
