from .repositories import MemberRepository
from django.db import transaction
from account.models import User

class MemberService:
    def __init__(self):
        self.repo = MemberRepository()

    def list_members(self):
        return self.repo.get_all()

    def get_member(self, member_id):
        return self.repo.get_by_id(member_id)

    def create_member(self, data):
        return self.repo.create(data)

    def update_member(self, member_id, data):
        member = self.repo.get_by_id(member_id)
        if not member:
            return None
        return self.repo.update(member, data)

    def delete_member(self, member_id):
        member = self.repo.get_by_id(member_id)
        if not member:
            return False
        self.repo.delete(member)
        return True
    
    def get_member_for_user(self, user):
        return self.repo.get_all().filter(user=user).first()

    def create_member_with_user(self, data):
        with transaction.atomic():
            user = User.objects.create_user(
                username=data['username'],
                email=data['email'],
                password=data['password'],
                role='member',
            )
            member = self.repo.create({
                'user': user,
                'member_id': data['member_id'],
                'phone': data.get('phone', ''),
                'address': data.get('address', ''),
                'membership_date': data['membership_date'],
                'status': data.get('status', 'active'),
            })
            return member