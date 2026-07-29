from django.db import transaction
from rest_framework.permissions import IsAuthenticated
from rest_framework.mixins import RetrieveModelMixin, ListModelMixin, CreateModelMixin
from rest_framework.viewsets import GenericViewSet

from borrowings.models import Borrowing
from borrowings.serializers import BorrowSerializer, BorrowCreateSerializer


class BorrowingViewSet(CreateModelMixin, ListModelMixin, RetrieveModelMixin, GenericViewSet):
    queryset=Borrowing.objects.all()
    serializer_class=BorrowSerializer
    permission_classes=[IsAuthenticated]

    def get_queryset(self):
        return Borrowing.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.action == "create":
            return BorrowCreateSerializer
        return BorrowSerializer

    def perform_create(self, serializer):
        with transaction.atomic():
            serializer.save(user=self.request.user)
            book = serializer.validated_data["book"]
            book.inventory -= 1
            book.save()
