import os

import stripe

stripe.api_key = os.getenv("STRIPE_SECRET_KEY")


def charge_card(amount, currency, token):
    """Charge a card using the Stripe Charges API."""
    charge = stripe.Charge.create(
        amount=amount,
        currency=currency,
        source=token,
        description="One-time payment",
    )
    return charge.id


if __name__ == "__main__":
    print(charge_card(2000, "usd", "tok_visa"))
