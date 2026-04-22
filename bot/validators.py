"""
Input validators for CLI arguments.

All validators raise ValueError with a user-friendly message on failure
and return the cleaned value on success.
"""

from typing import Optional

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_LIMIT"}


def validate_side(side: str) -> str:
    """
    Validate and normalise the order side.

    Args:
        side: Raw side string from CLI.

    Returns:
        Upper-cased side string.

    Raises:
        ValueError: If side is not BUY or SELL.
    """
    side = side.strip().upper()
    if side not in VALID_SIDES:
        raise ValueError(
            f"Invalid side '{side}'. Must be one of: {', '.join(sorted(VALID_SIDES))}."
        )
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate and normalise the order type.

    Accepts 'STOP_LIMIT' or 'STOP-LIMIT' (with hyphen).

    Args:
        order_type: Raw order type string from CLI.

    Returns:
        Normalised order type string (underscore form).

    Raises:
        ValueError: If order type is unsupported.
    """
    order_type = order_type.strip().upper().replace("-", "_")
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(
            f"Invalid order type '{order_type}'. "
            f"Must be one of: {', '.join(sorted(VALID_ORDER_TYPES))}."
        )
    return order_type


def validate_quantity(quantity: float) -> float:
    """
    Validate that the quantity is a positive number.

    Args:
        quantity: Order quantity.

    Returns:
        The validated quantity.

    Raises:
        ValueError: If quantity is zero or negative.
    """
    if quantity <= 0:
        raise ValueError(
            f"Quantity must be a positive number, got {quantity}."
        )
    return quantity


def validate_price(price: Optional[float], order_type: str) -> Optional[float]:
    """
    Validate the price argument.

    Price is required for LIMIT and STOP_LIMIT orders.

    Args:
        price: Limit price (may be None for MARKET orders).
        order_type: Normalised order type.

    Returns:
        Validated price or None.

    Raises:
        ValueError: If price is missing or non-positive for LIMIT/STOP_LIMIT.
    """
    if order_type in ("LIMIT", "STOP_LIMIT"):
        if price is None:
            raise ValueError(
                f"Price is required for {order_type} orders. Use --price <value>."
            )
        if price <= 0:
            raise ValueError(
                f"Price must be a positive number, got {price}."
            )
    return price


def validate_stop_price(
    stop_price: Optional[float], order_type: str
) -> Optional[float]:
    """
    Validate the stop price argument.

    Stop price is required for STOP_LIMIT orders.

    Args:
        stop_price: Stop/trigger price (may be None for non-STOP orders).
        order_type: Normalised order type.

    Returns:
        Validated stop price or None.

    Raises:
        ValueError: If stop price is missing or non-positive for STOP_LIMIT.
    """
    if order_type == "STOP_LIMIT":
        if stop_price is None:
            raise ValueError(
                "Stop price is required for STOP_LIMIT orders. Use --stop-price <value>."
            )
        if stop_price <= 0:
            raise ValueError(
                f"Stop price must be a positive number, got {stop_price}."
            )
    return stop_price
