from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import IssuedBookSerializer, IssueBookRequestSerializer, ReturnBookRequestSerializer
from .services import CirculationService
from rest_framework.permissions import IsAuthenticated

class IssuedBookListView(APIView):
    def get(self, request):
        service = CirculationService()
        records = service.list_records()
        return Response(IssuedBookSerializer(records, many=True).data)


class IssuedBookDetailView(APIView):
    def get(self, request, pk):
        service = CirculationService()
        record = service.get_record(pk)
        if not record:
            return Response({"error": "Record not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(IssuedBookSerializer(record).data)


class IssueBookView(APIView):
    def post(self, request):
        serializer = IssueBookRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        service = CirculationService()
        result, code = service.issue_book(
            serializer.validated_data['book_id'],
            serializer.validated_data['member_id']
        )

        if code != 201:
            return Response(result, status=code)
        return Response(IssuedBookSerializer(result).data, status=code)


class ReturnBookView(APIView):
    def post(self, request):
        serializer = ReturnBookRequestSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        service = CirculationService()
        result, code = service.return_book(
            serializer.validated_data['issued_book_id']
        )

        if code != 200:
            return Response(result, status=code)
        return Response(IssuedBookSerializer(result).data, status=code)
from rest_framework.permissions import IsAuthenticated

class MyIssuedBooksView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        service = CirculationService()
        records = service.get_records_for_user(request.user)
        return Response(IssuedBookSerializer(records, many=True).data)