import pytest
from library.models import Author

# Тест с использованием фикстуры для автора и книги
# Тест без фикстуры
# Тест с несколькими авторами 
# параметизированный тест
# тест на удаление cascade 
# тест связаных запросов (тестируем forgenkey)

@pytest.mark.django_db
def test_author_fixture(author):
    assert author.name == "Тестовый автор"
    assert Author.objects.count() == 1

