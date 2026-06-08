from bot.client import BinanceClient
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import setup_logger

logger = setup_logger()


def place_market_order(client: BinanceClient, symbol: str, side: str, quantity: float) -> dict:
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    quantity = validate_quantity(str(quantity))

    params = {
        "symbol": symbol,
        "side": side,
        "type": "MARKET",
        "quantity": quantity
    }

    logger.info(f"Placing MARKET order: {symbol} {side} {quantity}")
    result = client.place_order(params)
    return result


def place_limit_order(client: BinanceClient, symbol: str, side: str, quantity: float, price: float) -> dict:
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    quantity = validate_quantity(str(quantity))
    price = validate_price(str(price))

    params = {
        "symbol": symbol,
        "side": side,
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "timeInForce": "GTC"
    }

    logger.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")
    result = client.place_order(params)
    return result


def print_order_result(result: dict):
    print("\n========== ORDER RESULT ==========")
    if "orderId" in result:
        print(f"✅ Order ID     : {result.get('orderId')}")
        print(f"   Symbol       : {result.get('symbol')}")
        print(f"   Side         : {result.get('side')}")
        print(f"   Type         : {result.get('type')}")
        print(f"   Status       : {result.get('status')}")
        print(f"   Quantity     : {result.get('origQty')}")
        print(f"   Executed Qty : {result.get('executedQty')}")
        print(f"   Avg Price    : {result.get('avgPrice', 'N/A')}")
    else:
        print(f"❌ Order Failed : {result.get('msg', 'Unknown error')}")
    print("==================================\n")