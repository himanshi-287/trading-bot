import argparse
import os
from dotenv import load_dotenv
from bot.client import BinanceClient
from bot.orders import place_market_order, place_limit_order, print_order_result
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger()


def get_client():
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")
    base_url = os.getenv("BASE_URL")

    if not api_key or not api_secret or not base_url:
        logger.error("Missing API credentials in .env file")
        raise ValueError("API_KEY, API_SECRET and BASE_URL must be set in .env file")

    return BinanceClient(api_key, api_secret, base_url)


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )
    parser.add_argument("--symbol", required=True, help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity e.g. 0.01")
    parser.add_argument("--price", required=False, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    print("\n========== ORDER REQUEST ==========")
    print(f"   Symbol     : {args.symbol.upper()}")
    print(f"   Side       : {args.side.upper()}")
    print(f"   Type       : {args.order_type.upper()}")
    print(f"   Quantity   : {args.quantity}")
    if args.price:
        print(f"   Price      : {args.price}")
    print("===================================\n")

    try:
        client = get_client()

        if args.order_type.upper() == "MARKET":
            result = place_market_order(
                client,
                args.symbol,
                args.side,
                args.quantity
            )
        elif args.order_type.upper() == "LIMIT":
            if not args.price:
                logger.error("Price is required for LIMIT orders")
                print("❌ Error: --price is required for LIMIT orders")
                return
            result = place_limit_order(
                client,
                args.symbol,
                args.side,
                args.quantity,
                args.price
            )
        else:
            print("❌ Invalid order type. Use MARKET or LIMIT")
            return

        print_order_result(result)

    except ValueError as e:
        logger.error(f"Validation error: {e}")
        print(f"❌ Validation Error: {e}")
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print(f"❌ Unexpected Error: {e}")


if __name__ == "__main__":
    main()