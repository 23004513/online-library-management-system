from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('return_book/<int:book_id>/',
         views.return_book,
         name='return_book'),

    path('issued_books/',
         views.issued_books,
         name='issued_books'),
]