from django.urls import path
from .views import MeView, LoginView, UserListView, UserDetailView, CreateStaffView

urlpatterns = [
    
    path('login/', LoginView.as_view(), name='login'),
    path('me/', MeView.as_view(), name='me'),
    path('staff/create/', CreateStaffView.as_view(), name='create_staff'),
    path('users/', UserListView.as_view(), name='user_list'),
    path('users/<int:pk>/', UserDetailView.as_view(), name='user_detail'),
]