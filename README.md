# payment-service

A minimal service for processing one-time card payments through the modern Stripe PaymentIntent API (SCA-ready).

## Requirements

- stripe>=5.0.0
- python-dotenv>=1.0.0

## Setup

Run 'pip install stripe python-dotenv' and set 'export STRIPE_SECRET_KEY=sk_test_...' or use a .env file.

## Usage

from payment import charge_card

result = charge_card(amount=2000, currency="usd", token="pm_card_visa")

print(f"PaymentIntent ID: {result}")

## Webhooks

In production, set up a webhook endpoint to handle payment_intent.succeeded and payment_intent.payment_failed events.