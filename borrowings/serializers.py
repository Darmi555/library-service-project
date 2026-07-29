from rest_framework import serializers

from books.serializers import BookSerializer
from borrowings.models import Borrowing


class BorrowSerializer(serializers.ModelSerializer):
    book = BookSerializer(read_only=True)
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model=Borrowing
        fields=("id", "book", "user", "borrow_date", "expected_return_date", "actual_return_date")


class BorrowCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model=Borrowing
        fields = ("book", "expected_return_date")

    def validate(self, attrs):
        book = attrs["book"]
        if book.inventory < 1:
            raise serializers.ValidationError(f"'{book.title}' is out of stock")
        return attrs
