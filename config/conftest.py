import pytest
from library.models import Author,Book

def pytest_configure():
    """Настраиваем Django перед запуском тестов"""
    import os
    import django
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    django.setup()


@pytest.fixture
def author():
    return Author.objects.create(name='Тестовый автор')

@pytest.fixture
def book(author):
    return Book.objects.create(title='Горе от ума', author = author)

@pytest.fixture
def multiply_author():
    authors = []
    for i in range(10):
        author = Author.objects.create(name=f'Автор {i}')
        authors.append(author)
    return authors

@pytest.fixture
def author_with_books():
    author = Author.objects.create(name = 'Шухрат')
    for i in range (10):
        Book.objects.create (title=f'Книга {i}',author=author)
        return author