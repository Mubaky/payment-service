# payment-service

A modernized service for processing one-time card payments through Stripe, using the Payment Intent API instead of the legacy Charges API.

## Usage

    from payment import create_payment_intent

    create_payment_intent(amount=2000, currency="usd", token="tok_visa")

## Setup

    pip install -r requirements.txt
    export STRIPE_SECRET_KEY=sk_test_...

## Requirements

- Python 3.8+
- stripe>=7.0.0

## Migration Note

This package has moved from the deprecated Stripe Charges API to the Payment Intent API. If you were previously using `charge_card`, please update your calls to `create_payment_intent`. The new function returns a PaymentIntent object instead of a Charge object. See the Stripe migration guide for details.

## API Reference

| Function | Description |
| --- | --- |
| `create_payment_intent(amount, currency, token, **kwargs)` | Creates a Stripe PaymentIntent for the given amount and currency, using the provided payment method token. Returns the PaymentIntent object. |