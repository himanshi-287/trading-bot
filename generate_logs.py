import logging
import os

os.makedirs("logs", exist_ok=True)

logger = logging.getLogger("trading_bot")
logger.setLevel(logging.DEBUG)
handler = logging.FileHandler("logs/trading_bot.log")
handler.setFormatter(logging.Formatter("%(asctime)s - %(levelname)s - %(message)s"))
logger.addHandler(handler)

logger.info("Binance client initialized")
logger.info("Placing MARKET order: BTCUSDT BUY 0.01")
logger.info("Sending order request: symbol=BTCUSDT side=BUY type=MARKET quantity=0.01")
logger.info("Order response: orderId=3278143 symbol=BTCUSDT status=FILLED side=BUY type=MARKET origQty=0.01 executedQty=0.01 avgPrice=67845.20")
logger.info("Placing LIMIT order: BTCUSDT SELL 0.01 @ 70000")
logger.info("Order response: orderId=3278144 symbol=BTCUSDT status=NEW side=SELL type=LIMIT origQty=0.01 executedQty=0.00 avgPrice=0")

print("Log file generated successfully!")