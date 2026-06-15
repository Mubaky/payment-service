import os

import stripe

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")


def charge_card(amount, currency, token):
    """Charge a card using the Stripe PaymentIntents API."""
    try:
        payment_intent = stripe.PaymentIntent.create(
            amount=amount,
            currency=currency,
            payment_method_data={
                "type": "card",
                "card": {"token": token}
            },
            description="One-time payment",
            confirm=True,
            automatic_payment_methods={"enabled": True},
        )
        return payment_intent.id
    except stripe.error.StripeError as e:
        # Provide meaningful error information
        raise e


if __name__ == "__main__":
    print(charge_card(2000, "usd", "tok_visa"))