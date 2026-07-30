import stripe
from config import settings

from payments.models import Payment, StatusType, PaymentType

stripe.api_key = settings.STRIPE_SECRET_KEY

def create_stripe_session(borrowing):
    total_time = (borrowing.expected_return_date - borrowing.borrow_date).days + 1
    total_cost = borrowing.book.daily_fee * total_time
    session = stripe.checkout.Session.create(
        mode="payment",
        line_items=[
            {
                "price_data": {
                    "currency": "usd",
                    "unit_amount": int(total_cost * 100),
                    "product_data": {"name": f"Borrowing: {borrowing.book}"},
                },
                "quantity": 1,
            }
        ],
        success_url="http://localhost:8000/api/payments/success/?session_id={CHECKOUT_SESSION_ID}",
        cancel_url="http://localhost:8000/api/payments/cancel/",
    )
    payment = Payment.objects.create(
        status=StatusType.PENDING,
        type=PaymentType.PAYMENT,
        borrowing=borrowing,
        session_url=session.url,
        session_id=session.id,
        money_to_pay=total_cost,
    )
    return payment