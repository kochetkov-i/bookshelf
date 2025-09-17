import random

from django.test import TestCase

from books.models import Book
from books.views.book.book_list_view import get_book_list
from books.views.book.book_view import get_book


class BookViewsTestCase(TestCase):
    def setUp(self) -> None:
        Book.objects.create(
            title='Гарри Поттер и философский камень',
            author_full_name='Дж. К. Роулинг',
            year_of_publishing='1997',
            copies_printed='1000',
            short_description='Описание Гарри Поттер и философский камень',
        )
        Book.objects.create(
            title='Гарри Поттер и Тайная комната',
            author_full_name='Дж. К. Роулинг',
            year_of_publishing='1998',
            copies_printed='1200',
            short_description='Описание Гарри Поттер и Тайная комната',
        )

    def test__book_list_view__get_book_list_count_objects(self) -> None:
        actual_books = get_book_list()

        self.assertEqual(len(actual_books), 2)

    def test__book_list_view__get_book_list_contains_created_book(self) -> None:
        expected_book = Book.objects.get(title="Гарри Поттер и философский камень")
        actual_books = get_book_list()

        self.assertIn(expected_book, actual_books)

    def test__book_view__get_book_exist(self) -> None:
        expected_book = Book.objects.get(title="Гарри Поттер и философский камень")
        actual_book = get_book(expected_book.pk)

        self.assertEqual(actual_book, expected_book)

    def test__book_view__get_book_not_exist(self) -> None:
        actual_book = get_book(random.randint(1000, 9000))

        self.assertEqual(actual_book, None)
