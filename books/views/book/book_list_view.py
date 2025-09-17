from django.db.models import QuerySet
from django.http import HttpRequest, HttpResponse, JsonResponse
from django.shortcuts import render

from books.models import Book


def get_book_list() -> QuerySet[Book]:
    return Book.objects.all()


def book_list_handler(request: HttpRequest) -> HttpResponse:
    books = get_book_list()
    return JsonResponse([b.to_json() for b in books], safe=False)


def book_list_view(request: HttpRequest) -> HttpResponse:
    books = get_book_list()

    return render(request, 'book_list_template.html', context={'books': books, 'title': 'Список книг'})
