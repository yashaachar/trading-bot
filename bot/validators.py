from bot.logging_config import get_logger

logger = get_logger("validators")

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def validate_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> None:
    """
    Validates all user inputs before placing an order.
    Raises ValueError with a clear message on any invalid input.
    """
    logger.debug(f"Validating inputs: symbol={symbol}, side={side}, order_type={order_type}, quantity={quantity}, price={price}")

    # Symbol
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a non-empty string (e.g. BTCUSDT).")
    symbol = symbol.upper()
    if not symbol.endswith("USDT"):
        raise ValueError(f"Symbol '{symbol}' does not look valid. Expected format: BTCUSDT, ETHUSDT, etc.")

    # Side
    if side.upper() not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Must be one of: {', '.join(VALID_SIDES)}.")

    # Order type
    if order_type.upper() not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type '{order_type}'. Must be one of: {', '.join(VALID_ORDER_TYPES)}.")

    # Quantity
    if quantity <= 0:
        raise ValueError(f"Quantity must be a positive number. Got: {quantity}.")

    # Price required for LIMIT
    if order_type.upper() == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        if price <= 0:
            raise ValueError(f"Price must be a positive number. Got: {price}.")

    logger.debug("Input validation passed.")
