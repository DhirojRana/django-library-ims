from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import AuthorSerializer
from .services import AuthorService

class AuthorListCreateView(APIView):
    def get(self, request):
        service = AuthorService()
        authors = service.list_authors()
        serializer = AuthorSerializer(authors, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AuthorSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        service = AuthorService()
        author = service.create_author(serializer.validated_data)
        return Response(AuthorSerializer(author).data, status=status.HTTP_201_CREATED)


class AuthorDetailView(APIView):
    def get(self, request, pk):
        service = AuthorService()
        author = service.get_author(pk)
        if not author:
            return Response({"error": "Author not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(AuthorSerializer(author).data)

    def put(self, request, pk):
        serializer = AuthorSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        service = AuthorService()
        author = service.update_author(pk, serializer.validated_data)
        if not author:
            return Response({"error": "Author not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(AuthorSerializer(author).data)

    def delete(self, request, pk):
        service = AuthorService()
        deleted = service.delete_author(pk)
        if not deleted:
            return Response({"error": "Author not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)