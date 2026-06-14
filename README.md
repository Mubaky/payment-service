# payment-service

A minimal service for processing one-time card payments through Stripe.

## Usage

```python
from payment import charge_card

charge_card(amount=2000, currency="usd", token="tok_visa")
```

## Setup

```bash
pip install -r requirements.txt
export STRIPE_SECRET_KEY=sk_test_...
```
