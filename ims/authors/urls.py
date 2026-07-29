from django.urls import path
from .views import AuthorListCreateView, AuthorDetailView

urlpatterns = [
    path('', AuthorListCreateView.as_view(), name='author_list_create'),
    path('<int:pk>/', AuthorDetailView.as_view(), name='author_detail'),
]