from datetime import date

from django.db import transaction
from rest_framework import status
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.mixins import RetrieveModelMixin, ListModelMixin, CreateModelMixin
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from borrowings.models import Borrowing
from borrowings.serializers import BorrowSerializer, BorrowCreateSerializer
from payments.services import create_stripe_session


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
            borrowing = serializer.save(user=self.request.user)
            borrowing.book.inventory -= 1
            borrowing.book.save()
            return create_stripe_session(borrowing)

    @action(detail=True, methods=["post"], url_path="return")
    def return_borrowing(self, request, pk=None):
        borrowing = self.get_object()
        if borrowing.actual_return_date is not None:
            raise ValidationError("This borrowing has already been returned")
        with transaction.atomic():
            borrowing.actual_return_date = date.today()
            borrowing.save()
            borrowing.book.inventory += 1
            borrowing.book.save()
        return Response({"detail": "Book has been returned"}, status=status.HTTP_200_OK)
