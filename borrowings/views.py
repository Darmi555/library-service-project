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
        is_active = self.request.query_params.get("is_active", None)
        queryset = Borrowing.objects.all()
        if is_active == "true":
            queryset = queryset.filter(actual_return_date__isnull=True)
        elif is_active == "false":
            queryset = queryset.filter(actual_return_date__isnull=False)
        if self.request.user.is_staff:
            user_id = self.request.query_params.get("user_id", None)
            if user_id:
                queryset = queryset.filter(user_id=user_id)
            return queryset
        return queryset.filter(user=self.request.user)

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
