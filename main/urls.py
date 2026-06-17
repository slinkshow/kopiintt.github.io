from django.urls import path
from . import views
urlpatterns = [
    path('', views.index),
    path('index.html', views.index),
    path('statistics.html', views.statistics),
    path('types.html', views.types),
    path('hacked.html', views.hacked),
    path('base.html', views.base),
    path('vk.html', views.vk),
    path('tg.html', views.tg),
    path('max.html', views.max),
    path('test.html', views.test),
    path('generator.html', views.generator),
    path('unic.html', views.unic),
    path('articles.html', views.articles),
]
