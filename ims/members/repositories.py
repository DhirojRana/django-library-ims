from .models import Member

class MemberRepository:
    def get_all(self):
        return Member.objects.select_related('user').all()

    def get_by_id(self, member_id):
        return Member.objects.select_related('user').filter(id=member_id).first()

    def create(self, data):
        return Member.objects.create(**data)

    def update(self, member, data):
        for key, value in data.items():
            setattr(member, key, value)
        member.save()
        return member

    def delete(self, member):
        member.delete()