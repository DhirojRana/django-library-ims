from django.urls import path
from .views import IssuedBookListView, IssuedBookDetailView, IssueBookView, ReturnBookView, MyIssuedBooksView

urlpatterns = [
    path('', IssuedBookListView.as_view(), name='issued_list'),
    path('<int:pk>/', IssuedBookDetailView.as_view(), name='issued_detail'),
    path('issue/', IssueBookView.as_view(), name='issue_book'),
    path('return/', ReturnBookView.as_view(), name='return_book'),
    path('my-books/', MyIssuedBooksView.as_view(), name='my_issued_books'),
]