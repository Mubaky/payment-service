import os
import uuid
import logging
from typing import Optional

import stripe
from stripe.error import StripeError, CardError, InvalidRequestError, AuthenticationError, APIConnectionError

# Setup logging
logger = logging.getLogger(__name__)

# Load and validate Stripe secret key
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")
if not stripe.api_key:
    raise ValueError("Missing STRIPE_SECRET_KEY environment variable. Set it before running the module.")


def charge_card(amount: int, currency: str, token: str, metadata: Optional[dict] = None) -> str:
    """Charge a card using the modern Stripe PaymentIntent API.

    Args:
        amount: Amount in cents.
        currency: Three-letter ISO currency code (e.g., 'usd').
        token: Payment method ID (e.g., 'pm_card_visa') or token.
        metadata: Optional dictionary of customer metadata.

    Returns:
        The PaymentIntent ID string.

    Raises:
        StripeError: If the payment fails after retry.
    """
    # Generate idempotency key for safe retries
    idempotency_key = uuid.uuid4().hex

    try:
        payment_intent = stripe.PaymentIntent.create(
            amount=amount,
            currency=currency,
            payment_method=token,
            confirm=True,
            automatic_payment_methods={"enabled": True},
            description="One-time payment",
            metadata=metadata or {},
            idempotency_key=idempotency_key,
        )
        logger.info("PaymentIntent created successfully. ID: %s", payment_intent.id)
        return payment_intent.id

    except CardError as e:
        logger.error("Card error: %s (code: %s, param: %s)", e.user_message, e.code, e.param)
        raise
    except InvalidRequestError as e:
        logger.error("Invalid request: %s", e.user_message)
        raise
    except AuthenticationError as e:
        logger.error("Authentication error: %s", e.user_message)
        raise
    except APIConnectionError as e:
        logger.error("API connection error: %s", e.user_message)
        raise
    except StripeError as e:
        logger.error("Stripe error: %s", e.user_message)
        raise


if __name__ == "__main__":
    # Simple test with a test payment method
    # Ensure STRIPE_SECRET_KEY is set and use a test mode key
    try:
        result = charge_card(2000, "usd", "pm_card_visa")
        print("PaymentIntent ID:", result)
    except StripeError as e:
        print(f"Payment failed: {e.user_message}")