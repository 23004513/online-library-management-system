from django.db import models


class Book(models.Model):

    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    isbn = models.CharField(max_length=20)
    quantity = models.IntegerField()
    image = models.ImageField(upload_to='books/', null=True, blank=True)

    def __str__(self):
        return self.title


class IssueBook(models.Model):

    student_name = models.CharField(max_length=100)

    book = models.ForeignKey(Book, on_delete=models.CASCADE)

    issued_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.student_name