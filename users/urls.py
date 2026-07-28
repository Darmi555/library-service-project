from rest_framework_simplejwt import views as jwt_views
from django.urls import path

from users.views import UserRegistrationView, UserUpdateView

urlpatterns = [
    path('token/', jwt_views.TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', jwt_views.TokenRefreshView.as_view(), name='token_refresh'),
    path("", UserRegistrationView.as_view(), name="user"),
    path("me/", UserUpdateView.as_view(), name="me"),
]


app_name = "users"