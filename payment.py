import os
import uuid
from typing import Optional

import stripe

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")
stripe.api_version = "2024-11-20.acacia"


class PaymentError(Exception):
    """Custom exception for payment processing errors."""
    pass


def charge_card(
    amount: int,
    currency: str,
    token: str,
    idempotency_key: Optional[str] = None
) -> str:
    """
    Charge a card using Stripe Payment Intents API.

    This function replaces the deprecated Charges API with Payment Intents.
    The old `source` parameter is replaced with `payment_method`. For backward
    compatibility, the `token` parameter is still accepted and mapped to
    `payment_method` internally.

    Args:
        amount: Amount in the smallest currency unit (e.g., cents for USD).
        currency: Three-letter ISO currency code (e.g., "usd").
        token: Stripe token representing the card source (converted to payment_method).
        idempotency_key: Optional unique key for idempotent requests. If not provided,
                         a random one is generated.

    Returns:
        The ID of the created PaymentIntent.

    Raises:
        PaymentError: If the payment fails due to card errors, invalid requests,
                      or other Stripe errors.

    Breaking changes:
        - Returns PaymentIntent ID instead of Charge ID.
        - Uses automatic payment methods (cards by default).
    """
    if idempotency_key is None:
        idempotency_key = uuid.uuid4().hex

    try:
        payment_intent = stripe.PaymentIntent.create(
            amount=amount,
            currency=currency,
            payment_method=token,      # backward compatible: token → payment_method
            confirm=True,
            description="One-time payment",
            automatic_payment_methods={"enabled": True},
            idempotency_key=idempotency_key,
        )
    except stripe.error.CardError as e:
        raise PaymentError(f"Card declined: {e.error.message}")
    except stripe.error.InvalidRequestError as e:
        raise PaymentError(f"Invalid request: {e.error.message}")
    except stripe.error.StripeError as e:
        raise PaymentError(f"Stripe error: {e.error.message}")

    return payment_intent.id


if __name__ == "__main__":
    print(charge_card(2000, "usd", "tok_visa"))