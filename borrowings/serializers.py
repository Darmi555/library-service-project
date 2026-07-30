from rest_framework import serializers

from books.serializers import BookSerializer
from borrowings.models import Borrowing
from payments.serializers import PaymentSerializer


class BorrowSerializer(serializers.ModelSerializer):
    book = BookSerializer(read_only=True)
    user = serializers.StringRelatedField(read_only=True)
    payments = PaymentSerializer(read_only=True, many=True)

    class Meta:
        model=Borrowing
        fields=("id", "book", "user", "borrow_date", "expected_return_date", "actual_return_date", "payments")


class BorrowCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model=Borrowing
        fields = ("id", "book", "expected_return_date")

    def validate(self, attrs):
        book = attrs["book"]
        if book.inventory < 1:
            raise serializers.ValidationError(f"'{book.title}' is out of stock")
        return attrs
