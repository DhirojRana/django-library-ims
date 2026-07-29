from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import MemberSerializer
from .services import MemberService
from rest_framework.permissions import IsAuthenticated

class MemberListCreateView(APIView):
    def get(self, request):
        service = MemberService()
        members = service.list_members()
        return Response(MemberSerializer(members, many=True).data)

    def post(self, request):
        serializer = MemberSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        service = MemberService()
        member = service.create_member(serializer.validated_data)
        return Response(MemberSerializer(member).data, status=status.HTTP_201_CREATED)


class MemberDetailView(APIView):
    def get(self, request, pk):
        service = MemberService()
        member = service.get_member(pk)
        if not member:
            return Response({"error": "Member not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(MemberSerializer(member).data)

    def put(self, request, pk):
        service = MemberService()
        member = service.get_member(pk)
        if not member:
            return Response({"error": "Member not found"}, status=status.HTTP_404_NOT_FOUND)

        serializer = MemberSerializer(member, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        updated_member = service.update_member(pk, serializer.validated_data)
        return Response(MemberSerializer(updated_member).data)

    def delete(self, request, pk):
            service = MemberService()
            deleted = service.delete_member(pk)
            if not deleted:
                return Response({"error": "Member not found"}, status=status.HTTP_404_NOT_FOUND)
            return Response(status=status.HTTP_204_NO_CONTENT)
        
        
class MyProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        service = MemberService()
        member = service.get_member_for_user(request.user)
        if not member:
            return Response({"error": "No member profile linked to this account"}, status=status.HTTP_404_NOT_FOUND)
        return Response(MemberSerializer(member).data) 

class CreateMemberView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if request.user.role not in ('admin', 'librarian'):
            return Response({"error": "Not authorized to create members"}, status=status.HTTP_403_FORBIDDEN)

        required = ['username', 'email', 'password', 'member_id', 'membership_date']
        missing = [f for f in required if f not in request.data]
        if missing:
            return Response({"error": f"Missing fields: {', '.join(missing)}"}, status=status.HTTP_400_BAD_REQUEST)

        service = MemberService()
        try:
            member = service.create_member_with_user(request.data)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(MemberSerializer(member).data, status=status.HTTP_201_CREATED)