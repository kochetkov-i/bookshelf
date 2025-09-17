from django.contrib import admin
from django.urls import path

from books.views.book.book_list_view import book_list_handler, book_list_view
from books.views.book.book_view import book_details_handler, book_details_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/<int:book_id>/', book_details_view, name='book_details'),
    path('api/books/<int:book_id>/', book_details_handler),
    path('books/', book_list_view),
    path('api/books/', book_list_handler)
]
