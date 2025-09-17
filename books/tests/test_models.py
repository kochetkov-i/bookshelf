from django.test import TestCase

from books.models import Book


class BookModelTestCase(TestCase):
    def setUp(self) -> None:
        Book.objects.create(
            title='Гарри Поттер и философский камень',
            author_full_name='Дж. К. Роулинг',
            year_of_publishing='1997',
            copies_printed='1000',
            short_description='Описание Гарри Поттер и философский камень',
        )

    def test__book_model__print_object(self) -> None:
        actual_book = Book.objects.get(title="Гарри Поттер и философский камень")

        self.assertEqual(actual_book.__str__(), f"{actual_book.title} ({actual_book.author_full_name})")

    def test__book_model__title_to_dict(self) -> None:
        book = Book.objects.get(title="Гарри Поттер и философский камень")
        actual_book_dict = book.to_json()
        expected_dict = {
            'id': book.pk,
            'title': book.title,
            'author_full_name': book.author_full_name,
            'year_of_publishing': book.year_of_publishing,
            'copies_printed': book.copies_printed,
            'short_description': book.short_description,
        }

        self.assertDictEqual(actual_book_dict, expected_dict)
