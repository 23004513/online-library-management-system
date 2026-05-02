from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Book, IssueBook
from datetime import date, timedelta


def home(request):

    query = request.GET.get('q')

    if query:
        books = Book.objects.filter(title__icontains=query)
    else:
        books = Book.objects.all()

    if request.method == "POST":

        if not request.user.is_authenticated:
            return redirect('/accounts/login/')

        student_name = request.POST['student_name']
        book_id = request.POST['book_id']

        book = Book.objects.get(id=book_id)

        if book.quantity > 0:

            IssueBook.objects.create(
                student_name=student_name,
                book=book,
                due_date=date.today() + timedelta(days=7)
            )

            book.quantity -= 1
            book.save()

        return redirect('/')

    return render(
        request,
        'home.html',
        {'books': books}
    )


@login_required
def return_book(request, book_id):

    book = Book.objects.get(id=book_id)

    issue = IssueBook.objects.filter(book=book).first()

    if issue:

        issue.delete()

        book.quantity += 1
        book.save()

    return redirect('/')


@login_required
def issued_books(request):

    books = IssueBook.objects.all()

    return render(
        request,
        'issued_books.html',
        {'books': books}
    )