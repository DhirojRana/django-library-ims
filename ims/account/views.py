from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from .serializers import (
    UserSerializer, RegisterSerializer, LoginSerializer, UpdateUserSerializer
)
from .services import UserService


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        service = UserService()
        user = service.register_user(serializer.validated_data)
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        service = UserService()
        result = service.login_user(
            serializer.validated_data['username'],
            serializer.validated_data['password']
        )
        if result is None:
            return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)

        return Response({
            "user": UserSerializer(result['user']).data,
            "access": result['access'],
            "refresh": result['refresh'],
        })


class UserListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        service = UserService()
        users = service.list_users()
        return Response(UserSerializer(users, many=True).data)


class UserDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        service = UserService()
        user = service.get_user(pk)
        if not user:
            return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(UserSerializer(user).data)

    def put(self, request, pk):
        serializer = UpdateUserSerializer(data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        service = UserService()
        user = service.update_user(pk, serializer.validated_data)
        if not user:
            return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(UserSerializer(user).data)

    def delete(self, request, pk):
        service = UserService()
        deleted = service.delete_user(pk)
        if not deleted:
            return Response({"error": "User not found"}, status=status.HTTP_404_NOT_FOUND)
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(UserSerializer(request.user).data)



class CreateStaffView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if request.user.role != 'admin':
            return Response({"error": "Only admins can create staff accounts"}, status=status.HTTP_403_FORBIDDEN)

        serializer = RegisterSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        service = UserService()
        role = request.data.get('role', 'librarian')
        if role not in ('librarian', 'admin'):
            return Response({"error": "Invalid role"}, status=status.HTTP_400_BAD_REQUEST)

        data = serializer.validated_data
        data['role'] = role
        user = service.register_user_with_role(data)
        return Response(UserSerializer(user).data, status=status.HTTP_201_CREATED)