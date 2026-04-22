#!/usr/bin/env python3
"""
CLI entry point for the Binance Futures Testnet Trading Bot.

Usage examples:
    python cli.py --symbol BTCUSDT --side BUY  --type MARKET     --quantity 0.001
    python cli.py --symbol BTCUSDT --side SELL --type LIMIT      --quantity 0.001 --price 100000
    python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.001 --price 99000 --stop-price 99500
"""

import argparse
import sys

from bot.logging_config import setup_logging
from bot.client import get_futures_client
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price,
)
from bot.orders import place_order, format_response

# ── Initialise logger ────────────────────────────────────────────────
logger = setup_logging()


def build_parser() -> argparse.ArgumentParser:
    """Build and return the argument parser."""
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        description=(
            "Place MARKET, LIMIT, and STOP-LIMIT orders on "
            "Binance USDT-M Futures Testnet."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python cli.py --symbol BTCUSDT --side BUY  --type MARKET     --quantity 0.001\n"
            "  python cli.py --symbol BTCUSDT --side SELL --type LIMIT      --quantity 0.001 --price 100000\n"
            "  python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.001 --price 99000 --stop-price 99500\n"
        ),
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading pair symbol, e.g. BTCUSDT (auto upper-cased).",
    )
    parser.add_argument(
        "--side",
        required=True,
        help="Order side: BUY or SELL (case-insensitive).",
    )
    parser.add_argument(
        "--type",
        required=True,
        dest="order_type",
        help="Order type: MARKET, LIMIT, or STOP_LIMIT (case-insensitive).",
    )
    parser.add_argument(
        "--quantity",
        required=True,
        type=float,
        help="Order quantity (must be positive).",
    )
    parser.add_argument(
        "--price",
        type=float,
        default=None,
        help="Limit price (required for LIMIT and STOP_LIMIT orders).",
    )
    parser.add_argument(
        "--stop-price",
        type=float,
        default=None,
        help="Stop/trigger price (required for STOP_LIMIT orders).",
    )

    return parser


def print_order_summary(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None,
    stop_price: float | None,
) -> None:
    """Print a formatted order request summary before submission."""
    print()
    print("─" * 50)
    print("  ORDER REQUEST SUMMARY")
    print("─" * 50)
    print(f"  Symbol        : {symbol}")
    print(f"  Side          : {side}")
    print(f"  Order Type    : {order_type}")
    print(f"  Quantity      : {quantity}")
    if price is not None:
        print(f"  Price         : {price}")
    if stop_price is not None:
        print(f"  Stop Price    : {stop_price}")
    print("─" * 50)
    print()


def main() -> None:
    """Main entry point."""
    parser = build_parser()
    args = parser.parse_args()

    # ── Validate inputs ──────────────────────────────────────────────
    try:
        symbol = args.symbol.strip().upper()
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
        stop_price = validate_stop_price(args.stop_price, order_type)
    except ValueError as exc:
        logger.error("Validation error: %s", exc)
        print(f"\n❌  Validation Error: {exc}\n")
        sys.exit(1)

    # ── Print request summary ────────────────────────────────────────
    print_order_summary(symbol, side, order_type, quantity, price, stop_price)

    # ── Create Binance client ────────────────────────────────────────
    try:
        client = get_futures_client()
    except EnvironmentError as exc:
        logger.error("Environment error: %s", exc)
        print(f"\n❌  Configuration Error: {exc}\n")
        sys.exit(1)
    except Exception as exc:
        logger.error("Failed to initialise Binance client: %s", exc)
        print(f"\n❌  Client Error: {exc}\n")
        sys.exit(1)

    # ── Place the order ──────────────────────────────────────────────
    try:
        response = place_order(
            client=client,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price,
        )
        print(format_response(response))
        print("✅  Order placed successfully!\n")
    except Exception as exc:
        logger.error("Order failed: %s", exc)
        print(f"\n❌  Order Failed: {exc}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()
