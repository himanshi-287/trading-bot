# Binance Futures Testnet Trading Bot

A simplified Python trading bot that places Market and Limit orders on Binance Futures Testnet (USDT-M).

## Project Structure

    trading_bot/
      bot/
        __init__.py
        client.py
        orders.py
        validators.py
        logging_config.py
      cli.py
      requirements.txt
      README.md
      logs/trading_bot.log

## Setup Steps

1. Install dependencies:
   pip install -r requirements.txt

2. Configure API credentials in .env file:
   API_KEY=your_api_key
   API_SECRET=your_api_secret
   BASE_URL=https://testnet.binancefuture.com

## How to Run

Place a MARKET order:
   python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

Place a LIMIT order:
   python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 70000

## Assumptions

- Supported symbols: BTCUSDT, ETHUSDT, BNBUSDT
- Python 3.x required
- Testnet access restricted in some regions; use valid testnet API credentials

## Logging

All logs saved to logs/trading_bot.log