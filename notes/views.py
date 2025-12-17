# notes/views.py

from django.shortcuts import render


def home_view(request):
    """Створює тестові дані для нотаток і передає їх у шаблон."""

    # 1. Тестові дані (список нотаток)
    test_notes = [
        {'id': 1, 'title': 'Купити продукти', 'content': 'Молоко, хліб, яйця, сир.', 'created_at': '2025-12-15'},
        {'id': 2, 'title': 'Завдання по Django', 'content': 'Створити view, template та static-файл.',
         'created_at': '2025-12-16'},
        {'id': 3, 'title': 'Ідеї для відпочинку', 'content': 'Поїздка в Карпати або похід у кіно.',
         'created_at': '2025-12-14'},
    ]

    # 2. Створюємо контекст для шаблону
    context = {
        'page_title': 'Мої Нотатки',
        'notes_list': test_notes,
    }

    # 3. Рендеринг шаблону
    return render(request, 'notes/home.html', context)