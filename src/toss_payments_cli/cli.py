import argparse
import json
import os
import sys
from typing import Optional

from .core import TossClient


def _print_json(data) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2))


def cmd_get_payment(args) -> int:
    try:
        client = TossClient()
        data = client.get_payment(args.payment_key)
        _print_json(data)
        return 0
    except ValueError as ve:
        print(f"error: {ve}", file=sys.stderr)
        return 2
    except Exception as e:
        print(f"http-error: {e}", file=sys.stderr)
        return 3


def cmd_cancel_payment(args) -> int:
    try:
        client = TossClient()
        amount: Optional[int] = None
        if args.amount is not None:
            try:
                amount = int(args.amount)
            except ValueError:
                print("error: --amount must be an integer (won)", file=sys.stderr)
                return 2
        data = client.cancel_payment(args.payment_key, args.reason, amount)
        _print_json(data)
        return 0
    except ValueError as ve:
        print(f"error: {ve}", file=sys.stderr)
        return 2
    except Exception as e:
        print(f"http-error: {e}", file=sys.stderr)
        return 3


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="toss-pay", description="Toss Payments CLI")
    sub = p.add_subparsers(dest="command", required=True)

    g = sub.add_parser("get-payment", help="Get payment details by paymentKey")
    g.add_argument("--payment-key", required=True, help="Toss paymentKey")
    g.set_defaults(func=cmd_get_payment)

    c = sub.add_parser("cancel-payment", help="Cancel (full or partial) a payment")
    c.add_argument("--payment-key", required=True, help="Toss paymentKey")
    c.add_argument("--reason", required=True, help="Cancel reason")
    c.add_argument("--amount", required=False, help="Partial cancel amount (won)")
    c.set_defaults(func=cmd_cancel_payment)

    return p


def main(argv=None) -> int:
    argv = argv or sys.argv[1:]
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
