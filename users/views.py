from django.shortcuts import render
from rest_framework import viewsets, generics, permissions
from rest_framework.permissions import AllowAny

from users.models import User
from users.serializers import UserCreateSerializer


class UserRegistrationView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserCreateSerializer
    permission_classes = [AllowAny]