from rest_framework import serializers
from .models import Book
from authors.serializers import AuthorSerializer
from categories.serializers import CategorySerializer

class BookSerializer(serializers.ModelSerializer):
    author_detail = AuthorSerializer(source='author', read_only=True)
    category_detail = CategorySerializer(source='category', read_only=True)

    class Meta:
        model = Book
        fields = [
            'id', 'book_id', 'isbn', 'title', 'quantity',
            'author', 'author_detail',
            'category', 'category_detail',
            'created_at', 'updated_at'
        ]