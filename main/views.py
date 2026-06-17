from django.shortcuts import render
from .models import Article


def index(request):
    try:
        hero_article = Article.objects.get(slug='hero')
    except Article.DoesNotExist:
        hero_article = None

    try:
        steps_article = Article.objects.get(slug='steps')
    except Article.DoesNotExist:
        steps_article = None

    context = {
        'hero_article': hero_article,
        'steps_article': steps_article,
    }

    # ВОТ ЗДЕСЬ ДОБАВИЛИ main/
    return render(request, 'main/index.html', context)


def statistics(request):
    # Пытаемся получить статью со статистикой из БД.
    # Замените 'statistics' на тот slug, который реально указан у статьи в админке
    try:
        stat_article = Article.objects.get(slug='statistics')
    except Article.DoesNotExist:
        stat_article = None

    context = {
        'stat_article': stat_article,
    }

    return render(request, 'main/statistics.html', context)

def types(request):
    # Пытаемся получить статью со статистикой из БД.
    # Замените 'statistics' на тот slug, который реально указан у статьи в админке
    try:
        types_article = Article.objects.get(slug='types')
    except Article.DoesNotExist:
        stat_article = None

    context = {
        'types_article': types_article,
    }

    return render(request, 'main/types.html', context)


def hacked(request):
    # Пытаемся получить статью со статистикой из БД.
    # Замените 'statistics' на тот slug, который реально указан у статьи в админке
    try:
        hacked_article = Article.objects.get(slug='hacked')
    except Article.DoesNotExist:
        stat_article = None

    context = {
        'hacked_article': hacked_article,
    }

    return render(request, 'main/hacked.html', context)

def base(request):
    # Пытаемся получить статью со статистикой из БД.
    # Замените 'statistics' на тот slug, который реально указан у статьи в админке
    try:
        base_article = Article.objects.get(slug='base')
    except Article.DoesNotExist:
        stat_article = None

    context = {
        'base_article': base_article,
    }

    return render(request, 'main/base.html', context)

def vk(request):
    # Пытаемся получить статью со статистикой из БД.
    # Замените 'statistics' на тот slug, который реально указан у статьи в админке
    try:
        vk_article = Article.objects.get(slug='vk')
    except Article.DoesNotExist:
        stat_article = None

    context = {
        'vk_article': vk_article,
    }

    return render(request, 'main/vk.html', context)


def tg(request):
    # Пытаемся получить статью со статистикой из БД.
    # Замените 'statistics' на тот slug, который реально указан у статьи в админке
    try:
        tg_article = Article.objects.get(slug='tg')
    except Article.DoesNotExist:
        stat_article = None

    context = {
        'tg_article': tg_article,
    }

    return render(request, 'main/tg.html', context)

def max(request):
    # Пытаемся получить статью со статистикой из БД.
    # Замените 'statistics' на тот slug, который реально указан у статьи в админке
    try:
        max_article = Article.objects.get(slug='max')
    except Article.DoesNotExist:
        stat_article = None

    context = {
        'max_article': max_article,
    }

    return render(request, 'main/max.html', context)

# main/views.py
from django.shortcuts import render

def test(request):
    return render(request, 'main/test.html')

def generator(request):
    return render(request, 'main/generator.html')

def unic(request):
    return render(request, 'main/unic.html')

from django.shortcuts import render
from .models import Article

def articles(request):
    # Фильтруем: берем только статьи для раздела "Статьи"
    articles = Article.objects.filter(category='blog').order_by('-created_at')
    return render(request, 'main/articles.html', {'articles': articles})

