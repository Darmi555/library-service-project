from django.db import models

from borrowings.models import Borrowing


class StatusType(models.TextChoices):
    PAID = "PAID", "Paid"
    PENDING = "PENDING", "Pending"

class PaymentType(models.TextChoices):
    PAYMENT = "PAYMENT", "Payment"
    FINE = "FINE", "Fine"

class Payment(models.Model):
    status = models.CharField(choices=StatusType, default=StatusType.PENDING, max_length=7)
    type = models.CharField(choices=PaymentType, default=PaymentType.PAYMENT, max_length=7)
    borrowing = models.ForeignKey(Borrowing, related_name="payments", on_delete=models.CASCADE)
    session_url = models.URLField(blank=True)
    session_id = models.CharField(blank=True, max_length=128)
    money_to_pay = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Payment #{self.pk} - {self.status}({self.type}) - {self.money_to_pay}"