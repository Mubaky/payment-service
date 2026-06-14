from __future__ import annotations

import os
from typing import Dict, Optional

import stripe

# Initialize Stripe with the secret key
stripe.api_key = os.getenv("STRIPE_SECRET_KEY")
# Modern alternative: client = stripe.StripeClient(os.getenv("STRIPE_SECRET_KEY"))


def create_payment_intent(
    amount: int,
    currency: str = "usd",
    payment_method_id: Optional[str] = None,
    token: Optional[str] = None,
) -> Dict[str, str]:
    """
    Create a PaymentIntent for processing a payment.

    This replaces the deprecated Charges API. The returned client_secret
    must be passed to the frontend (Stripe.js) to confirm the payment.

    Args:
        amount: Amount in the smallest currency unit (e.g., cents for USD).
        currency: ISO 4217 currency code (default: "usd").
        payment_method_id: A Stripe PaymentMethod ID (optional if using token).
        token: A legacy Stripe token (e.g., from Stripe.js v2).

    Returns:
        dict with 'payment_intent_id' and 'client_secret'.

    Raises:
        stripe.error.CardError: If the card is declined.
        stripe.error.InvalidRequestError: If the request is invalid.
        stripe.error.StripeError: For other Stripe API errors.
    """
    try:
        payment_intent_params = {
            "amount": amount,
            "currency": currency,
            "description": "One-time payment",
        }

        if payment_method_id:
            payment_intent_params["payment_method"] = payment_method_id
        elif token:
            payment_intent_params["payment_method_data"] = {
                "type": "card",
                "card": {"token": token},
            }

        payment_intent = stripe.PaymentIntent.create(**payment_intent_params)

        return {
            "payment_intent_id": payment_intent.id,
            "client_secret": payment_intent.client_secret,
        }

    except stripe.error.CardError as e:
        raise stripe.error.CardError(
            f"Card was declined: {e.error.message}",
            param=e.error.param,
            code=e.error.code,
            http_status=e.http_status,
            json_body=e.json_body,
            headers=e.headers,
        )
    except stripe.error.InvalidRequestError as e:
        raise stripe.error.InvalidRequestError(
            message=f"Invalid request: {e.message}",
            param=e.param,
            code=e.code,
            http_status=e.http_status,
            json_body=e.json_body,
            headers=e.headers,
        )
    except stripe.error.StripeError as e:
        raise stripe.error.StripeError(
            message=f"Stripe API error: {e.message}",
            http_status=e.http_status,
            json_body=e.json_body,
            headers=e.headers,
        )


if __name__ == "__main__":
    result = create_payment_intent(2000, "usd", token="tok_visa")
    print(f"PaymentIntent ID: {result['payment_intent_id']}")
    print(f"Client Secret: {result['client_secret']}")