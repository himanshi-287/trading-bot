from bot.logging_config import setup_logger

logger = setup_logger()

VALID_SYMBOLS = ["BTCUSDT", "ETHUSDT", "BNBUSDT"]
VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT"]


def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper().strip()
    if symbol not in VALID_SYMBOLS:
        logger.error(f"Invalid symbol: {symbol}")
        raise ValueError(f"Invalid symbol '{symbol}'. Choose from: {VALID_SYMBOLS}")
    return symbol


def validate_side(side: str) -> str:
    side = side.upper().strip()
    if side not in VALID_SIDES:
        logger.error(f"Invalid side: {side}")
        raise ValueError(f"Invalid side '{side}'. Choose BUY or SELL.")
    return side


def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper().strip()
    if order_type not in VALID_ORDER_TYPES:
        logger.error(f"Invalid order type: {order_type}")
        raise ValueError(f"Invalid order type '{order_type}'. Choose MARKET or LIMIT.")
    return order_type


def validate_quantity(quantity: str) -> float:
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError()
        return qty
    except ValueError:
        logger.error(f"Invalid quantity: {quantity}")
        raise ValueError(f"Invalid quantity '{quantity}'. Must be a positive number.")


def validate_price(price: str) -> float:
    try:
        p = float(price)
        if p <= 0:
            raise ValueError()
        return p
    except ValueError:
        logger.error(f"Invalid price: {price}")
        raise ValueError(f"Invalid price '{price}'. Must be a positive number.")