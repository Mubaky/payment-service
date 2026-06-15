# payment-service

A modernized service for processing payments through the Stripe PaymentIntent API.

## Usage

[python]
from payment import create_payment_intent

result = create_payment_intent(amount=2000, currency="usd", payment_method_id="pm_card_visa")
print(result)  # {"id": "pi_...", "client_secret": "...", "status": "succeeded"}
[/python]

## Migration from Legacy Charge API

The legacy charge_card function is still available but deprecated. To migrate:

- Replace charge_card(amount, currency, token) with create_payment_intent(amount, currency, payment_method_id)
- Use pm_card_visa instead of tok_visa for test payments
- The new function returns a dict with id, client_secret, and status

## Setup

[bash]
pip install -r requirements.txt
export STRIPE_SECRET_KEY=sk_test_...
[/bash]