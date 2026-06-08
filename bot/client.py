import hmac
import hashlib
import time
import requests
from urllib.parse import urlencode
from bot.logging_config import setup_logger

logger = setup_logger()

class BinanceClient:
    def __init__(self, api_key: str, api_secret: str, base_url: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })
        logger.info("Binance client initialized")

    def _sign(self, params: dict) -> dict:
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def get_server_time(self):
        url = f"{self.base_url}/fapi/v1/time"
        response = self.session.get(url)
        return response.json()

    def place_order(self, params: dict) -> dict:
        url = f"{self.base_url}/fapi/v1/order"
        signed_params = self._sign(params)
        logger.info(f"Sending order request: {params}")
        try:
            response = self.session.post(url, params=signed_params)
            result = response.json()
            logger.info(f"Order response: {result}")
            return result
        except requests.exceptions.RequestException as e:
            logger.error(f"Network error: {e}")
            raise