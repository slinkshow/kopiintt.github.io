from django.db import models
from django.utils.text import slugify


class Article(models.Model):
    # Задаем варианты категорий
    CATEGORY_CHOICES = (
        ('blog', 'Статья (для страницы articles)'),
        ('page', 'Контент страницы (index, hero и т.д.)'),
    )

    title = models.CharField(max_length=200, verbose_name="Заголовок")
    slug = models.SlugField(unique=True, blank=True, max_length=250)

    # Новое поле для разделения
    category = models.CharField(
        max_length=10,
        choices=CATEGORY_CHOICES,
        default='blog',
        verbose_name="Категория"
    )

    content = models.TextField(verbose_name="Текст статьи (Markdown)")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.title} ({self.get_category_display()})"

    class Meta:
        verbose_name = "Статья (Все)"
        verbose_name_plural = "Все статьи"


# --- ПРОКСИ МОДЕЛИ ДЛЯ АДМИНКИ ---

class BlogArticle(Article):
    class Meta:
        proxy = True  # Указывает, что новую таблицу в БД создавать не нужно
        verbose_name = "Статья для блога"
        verbose_name_plural = "1. Статьи для блога (articles.html)"


class PageArticle(Article):
    class Meta:
        proxy = True
        verbose_name = "Контент страницы"
        verbose_name_plural = "2. Контент страниц (index и др.)"