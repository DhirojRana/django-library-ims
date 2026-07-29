from rest_framework import serializers
from .models import Member
from account.serializers import UserSerializer

class MemberSerializer(serializers.ModelSerializer):
    user_detail = UserSerializer(source='user', read_only=True)

    class Meta:
        model = Member
        fields = [
            'id', 'user', 'user_detail', 'member_id',
            'phone', 'address', 'membership_date', 'status', 'created_at'
        ]