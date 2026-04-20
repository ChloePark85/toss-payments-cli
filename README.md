# Toss Payments CLI

Minimal command-line client for Toss Payments Core API.

Features:
- Retrieve payment details by paymentKey
- Cancel a payment with reason and optional partial cancel amount

Status: v0.1.0 (minimal working subset)

## Requirements
- Python 3.8+
- Toss Payments secret key (test or live)

Set your secret key (Basic auth user is the secret key; password is blank):

```bash
export TOSS_SECRET_KEY="test_sk_xxx"  # or live key
```

## Installation

Using pipx (recommended):

```bash
pipx install .
```

Using pip:

```bash
pip install .
```

## Usage

```bash
# Show help
toss-pay -h

# Get payment details
toss-pay get-payment --payment-key {paymentKey}

# Cancel payment (full)
toss-pay cancel-payment --payment-key {paymentKey} --reason "Customer requested"

# Cancel payment (partial)
toss-pay cancel-payment --payment-key {paymentKey} --reason "Partial refund" --amount 5000
```

By default, the CLI targets the official Toss Payments API host:
- Base URL: https://api.tosspayments.com/v1

You can override with env var (for testing/mocking):

```bash
export TOSS_BASE_URL="https://api.tosspayments.com/v1"
```

## Configuration
- TOSS_SECRET_KEY (required): Toss Payments API secret key.
- TOSS_BASE_URL (optional): Defaults to https://api.tosspayments.com/v1
- HTTP(S)_PROXY/NO_PROXY respected via requests

## Exit codes
- 0: success
- 2: usage error or missing env
- 3: HTTP error from Toss API

## Development

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e .
pytest -q
```

## References
- Toss Payments Core API docs: https://docs.tosspayments.com/reference#tag/Payments

## License
MIT
