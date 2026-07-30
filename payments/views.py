import stripe
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response

from payments.models import Payment, StatusType
from payments.serializers import PaymentSerializer


class PaymentViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Payment.objects.all()
        user = self.request.user
        if user.is_staff:
            return queryset
        return queryset.filter(borrowing__user=user)

    @action(detail=False, methods=["get"], url_path="success", permission_classes=[AllowAny])
    def success_payments(self, request):
        session_id = request.query_params.get("session_id", None)
        payment = Payment.objects.get(session_id=session_id)
        stripe_result = stripe.checkout.Session.retrieve(session_id)
        if stripe_result.payment_status == "paid":
            payment.status = StatusType.PAID
            payment.save()
            return Response({"data": "The payment was successful!"}, status=status.HTTP_200_OK)
        return Response({"data": "The payment was not successful, try again." }, status=status.HTTP_200_OK)
