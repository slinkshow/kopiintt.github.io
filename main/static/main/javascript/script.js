document.addEventListener("DOMContentLoaded", () => {
    // Настраиваем marked (опционально, для корректного переноса строк)
    marked.setOptions({
        breaks: true,
        gfm: true
    });

    // Функция для загрузки одного MD-файла в нужный блок
    async function loadMarkdown(filePath, elementId) {
        const element = document.getElementById(elementId);
        if (!element) return;

        try {
            // Добавляем timestamp (?t=...), чтобы браузер не кешировал файл при редактировании
            const response = await fetch(`${filePath}?t=${Date.now()}`);
            if (!response.ok) {
                throw new Error(`Ошибка загрузки: ${response.status}`);
            }
            const markdownText = await response.text();
            
            // Конвертируем Markdown в HTML и вставляем на страницу
            element.innerHTML = marked.parse(markdownText);
        } catch (error) {
            console.error(`Не удалось загрузить ${filePath}:`, error);
            element.innerHTML = `<p style="color: red;">Ошибка загрузки контента</p>`;
        }
    }

    // Запускаем загрузку для всех секций
    loadMarkdown('content/hero.md', 'hero-content');
    loadMarkdown('content/steps.md', 'steps-content');
    loadMarkdown('content/statistics.md', 'statistics-content');
    loadMarkdown('content/types.md', 'types-content');
    loadMarkdown('content/hacked.md', 'hacked-content');
    loadMarkdown('content/base.md', 'base-content');
    loadMarkdown('content/vk.md', 'md-content');
    loadMarkdown('content/tg.md', 'tg-content');
    loadMarkdown('content/max.md', 'max-content');
    loadMarkdown('content/test.md', 'quiz-content');
    loadMarkdown('content/articles.md', 'articles-content');
});