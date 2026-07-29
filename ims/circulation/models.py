from django.db import models
from books.models import Book
from members.models import Member

class IssuedBook(models.Model):
    STATUS_CHOICES = (
        ('issued', 'Issued'),
        ('returned', 'Returned'),
        ('late', 'Late'),
    )

    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='issued_records')
    member = models.ForeignKey(Member, on_delete=models.CASCADE, related_name='issued_records')
    issue_date = models.DateField()
    return_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='issued')

    def __str__(self):
        return f"{self.book.title} -> {self.member.member_id} ({self.status})"