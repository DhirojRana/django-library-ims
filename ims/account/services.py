from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .repositories import UserRepository

class UserService:
    def __init__(self):
        self.repo = UserRepository()

    def list_users(self):
        return self.repo.get_all()

    def get_user(self, user_id):
        return self.repo.get_by_id(user_id)

    def register_user(self, validated_data):
        return self.repo.create(validated_data)

    def login_user(self, username, password):
        user = authenticate(username=username, password=password)
        if user is None:
            return None

        refresh = RefreshToken.for_user(user)
        return {
            'user': user,
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

    def update_user(self, user_id, data):
        user = self.repo.get_by_id(user_id)
        if not user:
            return None
        return self.repo.update(user, data)

    def delete_user(self, user_id):
        user = self.repo.get_by_id(user_id)
        if not user:
            return False
        self.repo.delete(user)
        return True
    
    def register_user_with_role(self, validated_data):
        return self.repo.create(validated_data)
    
    def register_user(self, validated_data):
        validated_data['role'] = 'member'
        return self.repo.create(validated_data)