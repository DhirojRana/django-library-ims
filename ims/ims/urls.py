from django.urls import path, include
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('authors/', include('authors.urls')),
    path('categories/', include('categories.urls')),
    path('account/', include('account.urls')),
    path('books/', include('books.urls')),
    path('members/', include('members.urls')),
    path('circulation/', include('circulation.urls')),
    path('account/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]