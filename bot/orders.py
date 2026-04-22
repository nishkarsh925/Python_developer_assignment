"""
Order placement logic for Binance Futures Testnet.

Supports MARKET, LIMIT, and STOP_LIMIT order types.
"""

import logging
from typing import Any, Dict, Optional

from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException

logger = logging.getLogger("trading_bot")


def place_order(
    client: Client,
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: Optional[float] = None,
    stop_price: Optional[float] = None,
) -> Dict[str, Any]:
    """
    Place a futures order on Binance Testnet.

    Args:
        client: Configured Binance Client.
        symbol: Trading pair (e.g. BTCUSDT).
        side: BUY or SELL.
        order_type: MARKET, LIMIT, or STOP_LIMIT.
        quantity: Order quantity.
        price: Limit price (required for LIMIT / STOP_LIMIT).
        stop_price: Trigger price (required for STOP_LIMIT).

    Returns:
        API response dict.

    Raises:
        BinanceAPIException: On API-level errors.
        BinanceRequestException: On network-level errors.
    """
    params: Dict[str, Any] = {
        "symbol": symbol.upper(),
        "side": side,
        "type": _api_order_type(order_type),
        "quantity": quantity,
    }

    if order_type in ("LIMIT", "STOP_LIMIT"):
        params["price"] = str(price)
        params["timeInForce"] = "GTC"

    if order_type == "STOP_LIMIT":
        params["stopPrice"] = str(stop_price)

    logger.info("Placing %s %s order: %s", order_type, side, params)

    try:
        response = client.futures_create_order(**params)
        logger.info("Order response: %s", response)
        return response
    except BinanceAPIException as exc:
        logger.error("Binance API error [%s]: %s", exc.code, exc.message)
        raise
    except BinanceRequestException as exc:
        logger.error("Binance request error: %s", exc)
        raise
    except Exception as exc:
        logger.error("Unexpected error placing order: %s", exc)
        raise


def _api_order_type(order_type: str) -> str:
    """Map internal order type name to Binance API enum value."""
    mapping = {
        "MARKET": "MARKET",
        "LIMIT": "LIMIT",
        "STOP_LIMIT": "STOP",
    }
    return mapping.get(order_type, order_type)


def format_response(response: Dict[str, Any]) -> str:
    """
    Format the API response into a clean, human-readable string.

    Handles both standard order responses (MARKET/LIMIT) and
    algo-style responses (STOP orders) which use different field names.

    Args:
        response: Raw API response dict.

    Returns:
        Formatted string with key order details.
    """
    # Determine the order ID — standard orders use 'orderId', STOP uses 'algoId'
    order_id = response.get("orderId") or response.get("algoId", "N/A")

    # Determine quantity — standard uses 'origQty', STOP uses 'quantity'
    quantity = response.get("origQty") or response.get("quantity", "N/A")

    # Determine executed quantity
    executed_qty = response.get("executedQty", "N/A")

    # Determine order type — standard uses 'type', STOP uses 'algoType'
    order_type = response.get("type") or response.get("algoType", "N/A")

    # Determine status — standard uses 'status', STOP uses 'algoStatus'
    status = response.get("status") or response.get("algoStatus", "N/A")

    lines = [
        "",
        "═" * 50,
        "  ORDER EXECUTED SUCCESSFULLY",
        "═" * 50,
        f"  Order ID      : {order_id}",
        f"  Symbol        : {response.get('symbol', 'N/A')}",
        f"  Side          : {response.get('side', 'N/A')}",
        f"  Type          : {order_type}",
        f"  Status        : {status}",
        f"  Quantity      : {quantity}",
        f"  Executed Qty  : {executed_qty}",
        f"  Price         : {response.get('price', 'N/A')}",
        f"  Avg Price     : {response.get('avgPrice', 'N/A')}",
        f"  Time In Force : {response.get('timeInForce', 'N/A')}",
    ]

    # Show stop price if present
    stop_price = response.get("stopPrice") or response.get("triggerPrice")
    if stop_price:
        lines.append(f"  Stop Price    : {stop_price}")

    lines.extend(["═" * 50, ""])
    return "\n".join(lines)

