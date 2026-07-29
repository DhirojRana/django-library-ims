from .models import User

class UserRepository:
    def get_all(self):
        return User.objects.all()

    def get_by_id(self, user_id):
        return User.objects.filter(id=user_id).first()

    def get_by_username(self, username):
        return User.objects.filter(username=username).first()

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User.objects.create_user(password=password, **validated_data)
        return user

    def update(self, user, data):
        for key, value in data.items():
            setattr(user, key, value)
        user.save()
        return user

    def delete(self, user):
        user.delete()