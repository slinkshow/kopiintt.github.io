import os
import frontmatter
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from main.models import Article


class Command(BaseCommand):
    help = 'Импортирует .md файлы из Obsidian в базу данных Django'

    def add_arguments(self, parser):
        parser.add_argument('vault_path', type=str, help='Путь к папке Obsidian со статьями')

    def handle(self, *args, **options):
        vault_path = options['vault_path']

        if not os.path.exists(vault_path):
            self.stdout.write(self.style.ERROR(f'Путь {vault_path} не найден!'))
            return

        count_created = 0
        count_updated = 0

        for filename in os.listdir(vault_path):
            if filename.endswith('.md'):
                file_path = os.path.join(vault_path, filename)

                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        post = frontmatter.load(f)

                        # Заголовок берем из YAML (title: ...) или из имени файла
                        title = post.get('title', filename.replace('.md', ''))
                        content = post.content

                        # Генерируем уникальный slug на основе заголовка
                        # Если заголовок пустой, используем имя файла
                        base_slug = slugify(title) or slugify(filename.replace('.md', ''))

                        # update_or_create ищет запись по slug
                        # Если находит — обновляет title и content
                        # Если не находит — создает новую
                        article, created = Article.objects.update_or_create(
                            slug=base_slug,
                            defaults={
                                'title': title,
                                'content': content,
                            }
                        )

                        if created:
                            count_created += 1
                            self.stdout.write(self.style.SUCCESS(f'Создано: {title}'))
                        else:
                            count_updated += 1
                            self.stdout.write(self.style.WARNING(f'Обновлено: {title}'))

                except Exception as e:
                    self.stdout.write(self.style.ERROR(f'Ошибка при обработке {filename}: {e}'))

        self.stdout.write(self.style.SUCCESS(
            f'\nИмпорт завершен! Создано: {count_created}, Обновлено: {count_updated}'
        ))