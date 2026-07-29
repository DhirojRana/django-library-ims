from rest_framework import serializers
from .models import IssuedBook
from books.serializers import BookSerializer
from members.serializers import MemberSerializer

class IssuedBookSerializer(serializers.ModelSerializer):
    book_detail = BookSerializer(source='book', read_only=True)
    member_detail = MemberSerializer(source='member', read_only=True)

    class Meta:
        model = IssuedBook
        fields = [
            'id', 'book', 'book_detail', 'member', 'member_detail',
            'issue_date', 'return_date', 'status'
        ]


class IssueBookRequestSerializer(serializers.Serializer):
    book_id = serializers.IntegerField()
    member_id = serializers.IntegerField()


class ReturnBookRequestSerializer(serializers.Serializer):
    issued_book_id = serializers.IntegerField()