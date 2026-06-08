import time
import hmac
import hashlib
import requests
from urllib.parse import urlencode
from bot.logging_config import get_logger

logger = get_logger("client")

BASE_URL = "https://testnet.binancefuture.com"


class BinanceClient:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded",
        })

    def _sign(self, params: dict) -> dict:
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = signature
        return params

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> dict:
        endpoint = "/fapi/v1/order"
        url = BASE_URL + endpoint

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
        }

        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        params = self._sign(params)

        logger.info(f"Sending {order_type.upper()} {side.upper()} order → symbol={symbol}, qty={quantity}" +
                    (f", price={price}" if price else ""))
        logger.debug(f"Request params: {params}")

        try:
            response = self.session.post(url, data=params, timeout=10)
            logger.debug(f"Raw response [{response.status_code}]: {response.text}")
            response.raise_for_status()
            data = response.json()
            logger.info(f"Order placed successfully. OrderId={data.get('orderId')}, Status={data.get('status')}")
            return data

        except requests.exceptions.ConnectionError:
            logger.error("Network error: Could not connect to Binance Futures Testnet.")
            raise ConnectionError("Network error: Could not reach testnet.binancefuture.com. Check your connection.")

        except requests.exceptions.Timeout:
            logger.error("Request timed out.")
            raise TimeoutError("Request timed out. Try again.")

        except requests.exceptions.HTTPError as e:
            error_data = response.json() if response.content else {}
            logger.error(f"API error {response.status_code}: {error_data}")
            raise RuntimeError(f"API Error {response.status_code}: {error_data.get('msg', str(e))}")
