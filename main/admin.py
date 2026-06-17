from django.contrib import admin
from .models import Article, BlogArticle, PageArticle


# Базовый класс админки, чтобы не дублировать код
class BaseArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'category', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    list_filter = ('category',)  # Фильтр сбоку


# Регистрация раздела для статей блога
@admin.register(BlogArticle)
class BlogArticleAdmin(BaseArticleAdmin):
    def get_queryset(self, request):
        # Оставляем только те, у которых category='blog'
        return super().get_queryset(request).filter(category='blog')

    def save_model(self, request, obj, form, change):
        # При создании автоматически ставим нужную категорию
        obj.category = 'blog'
        super().save_model(request, obj, form, change)


# Регистрация раздела для контента страниц
@admin.register(PageArticle)
class PageArticleAdmin(BaseArticleAdmin):
    def get_queryset(self, request):
        # Оставляем только те, у которых category='page'
        return super().get_queryset(request).filter(category='page')

    def save_model(self, request, obj, form, change):
        obj.category = 'page'
        super().save_model(request, obj, form, change)

