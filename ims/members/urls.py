from django.urls import path
from .views import MemberListCreateView, MemberDetailView, MyProfileView, CreateMemberView

urlpatterns = [
    path('', MemberListCreateView.as_view(), name='member_list_create'),
    path('me/', MyProfileView.as_view(), name='my_profile'),
    path('<int:pk>/', MemberDetailView.as_view(), name='member_detail'),
    path('create-with-account/', CreateMemberView.as_view(), name='create_member_with_account'),
]