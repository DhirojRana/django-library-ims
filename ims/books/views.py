from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import BookSerializer
from .services import BookService

class BookListCreateView(APIView):
    def get(self, request):
        service = BookService()
        books = service.list_books()
        return Response(BookSerializer(books, many=True).data)

    def post(self, request):
        serializer = BookSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        service = BookService()
        book = service.create_book(serializer.validated_data)
        return Response(BookSerializer(book).data, status=status.HTTP_201_CREATED)


class BookDetailView(APIView):
    def get(self, request, pk):
        service = BookService()
        book = service.get_book(pk)
        if not book:
            return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(BookSerializer(book).data)

    def put(self, request, pk):
        service = BookService()
        book = service.get_book(pk)
        if not book:
            return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = BookSerializer(book, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated_book = service.update_book(pk, serializer.validated_data)
        return Response(BookSerializer(updated_book).data)

    def delete(self, request, pk):
        service = BookService()
        deleted = service.delete_book(pk)
        if not deleted:
            return Response({"error": "Book not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)