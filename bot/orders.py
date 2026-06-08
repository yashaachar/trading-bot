from bot.client import BinanceClient
from bot.validators import validate_inputs
from bot.logging_config import get_logger

logger = get_logger("orders")


def place_order(api_key: str, api_secret: str, symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> None:
    """
    Validates inputs, places the order via BinanceClient, and prints a clean summary.
    """

    # Step 1: Validate
    try:
        validate_inputs(symbol, side, order_type, quantity, price)
    except ValueError as e:
        logger.error(f"Validation failed: {e}")
        print(f"\n❌ Validation Error: {e}")
        return

    # Step 2: Print request summary
    print("\n" + "=" * 50)
    print("📋 ORDER REQUEST SUMMARY")
    print("=" * 50)
    print(f"  Symbol     : {symbol.upper()}")
    print(f"  Side       : {side.upper()}")
    print(f"  Order Type : {order_type.upper()}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    print("=" * 50)

    # Step 3: Place order
    client = BinanceClient(api_key, api_secret)
    try:
        response = client.place_order(symbol, side, order_type, quantity, price)

        # Step 4: Print response
        print("\n✅ ORDER PLACED SUCCESSFULLY")
        print("-" * 50)
        print(f"  Order ID     : {response.get('orderId', 'N/A')}")
        print(f"  Status       : {response.get('status', 'N/A')}")
        print(f"  Symbol       : {response.get('symbol', 'N/A')}")
        print(f"  Side         : {response.get('side', 'N/A')}")
        print(f"  Type         : {response.get('type', 'N/A')}")
        print(f"  Executed Qty : {response.get('executedQty', 'N/A')}")
        print(f"  Avg Price    : {response.get('avgPrice', 'N/A')}")
        print(f"  Time         : {response.get('updateTime', 'N/A')}")
        print("-" * 50)

        logger.info(f"Order summary printed. OrderId={response.get('orderId')}")

    except (ConnectionError, TimeoutError, RuntimeError) as e:
        print(f"\n❌ Order Failed: {e}")
        logger.error(f"Order failed: {e}")
