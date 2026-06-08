import argparse
import os
from dotenv import load_dotenv
from bot.orders import place_order

load_dotenv()


def main():
    parser = argparse.ArgumentParser(
        description="🤖 Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog="""
Examples:
  Market BUY:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

  Limit SELL:
    python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3000
        """
    )

    parser.add_argument("--symbol",   required=True,  help="Trading pair (e.g. BTCUSDT)")
    parser.add_argument("--side",     required=True,  help="BUY or SELL")
    parser.add_argument("--type",     required=True,  dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True,  type=float, help="Order quantity")
    parser.add_argument("--price",    required=False, type=float, default=None, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        print("\n❌ Error: API keys not found.")
        print("Please create a .env file with BINANCE_API_KEY and BINANCE_API_SECRET.")
        return

    place_order(
        api_key=api_key,
        api_secret=api_secret,
        symbol=args.symbol,
        side=args.side,
        order_type=args.order_type,
        quantity=args.quantity,
        price=args.price,
    )


if __name__ == "__main__":
    main()
