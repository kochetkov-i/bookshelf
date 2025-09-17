from django.http import HttpRequest, HttpResponse, HttpResponseNotFound, JsonResponse
from django.shortcuts import render

from books.models import Book


def get_book(book_id: int) -> Book | None:
    try:
        return Book.objects.get(pk=book_id)
    except Book.DoesNotExist:
        return None


def book_details_handler(request: HttpRequest, book_id: int) -> HttpResponse:
    book = get_book(book_id)

    if book is None:
        return HttpResponseNotFound()

    return JsonResponse(book.to_json())


def book_details_view(request: HttpRequest, book_id: int) -> HttpResponse:
    book = get_book(book_id)

    if book is None:
        return HttpResponseNotFound()

    return render(request, 'book_details_template.html', context={'book': book, 'title': book})
