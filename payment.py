import os
import stripe

client = stripe.StripeClient(api_key=os.getenv("STRIPE_SECRET_KEY"))


def charge_card(amount: int, currency: str, token: str) -> str:
    """Charge a card using the Stripe Payment Intents API."""
    try:
        # Convert legacy token (tok_*) to a PaymentMethod if needed.
        if token and token.startswith("tok_"):
            payment_method = client.payment_methods.create(
                type="card",
                card={"token": token},
            )
            payment_method_id = payment_method.id
        else:
            payment_method_id = token  # assume it's already a pm_ ID

        # Create and confirm the PaymentIntent in one step.
        payment_intent = client.payment_intents.create(
            amount=amount,
            currency=currency,
            payment_method_types=["card"],
            payment_method=payment_method_id,
            confirm=True,
            description="One-time payment",
        )
        return payment_intent.id
    except stripe.StripeError as e:
        # Modern error handling: log and re-raise.
        print(f"Stripe error: {e}")
        raise


if __name__ == "__main__":
    print(charge_card(2000, "usd", "tok_visa"))