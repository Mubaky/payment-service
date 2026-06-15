import os
import logging

from stripe import StripeClient
from stripe.errors import StripeError

stripe_client = StripeClient(os.getenv("STRIPE_SECRET_KEY"))


def charge_card(amount: int, currency: str, token: str) -> str:
    """Charge a card using the Stripe Payment Intents API.

    Args:
        amount: Amount in cents.
        currency: Three-letter ISO currency code.
        token: Stripe card token (e.g., tok_visa).

    Returns:
        Payment Intent ID (serves as the charge ID).
    """
    try:
        # Convert the token into a reusable PaymentMethod
        payment_method = stripe_client.payment_methods.create(
            type="card",
            card={"token": token},
        )
        intent = stripe_client.payment_intents.create(
            amount=amount,
            currency=currency,
            payment_method=payment_method.id,
            automatic_payment_methods={"enabled": True},
            confirm=True,
            confirmation_method="manual",
            description="One-time payment",
        )
        return intent.id
    except StripeError as e:
        logging.error(f"Stripe error during payment: {e}")
        raise


if __name__ == "__main__":
    print(charge_card(2000, "usd", "tok_visa"))