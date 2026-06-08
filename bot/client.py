from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from bot.logging_config import logger

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str):
        self.api_key = api_key
        self.api_secret = api_secret
        # Initialize client with testnet=True
        self.client = Client(api_key, api_secret, testnet=True)
        logger.info("BinanceFuturesClient initialized (Testnet).")

    def ping(self):
        """Test connectivity to the Futures API."""
        try:
            self.client.futures_ping()
            logger.info("Successfully pinged Binance Futures Testnet.")
            return True
        except (BinanceAPIException, BinanceRequestException) as e:
            logger.error(f"Failed to connect to Binance API: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected network error: {e}")
            raise

    def place_futures_order(self, **params):
        """Wrapper for futures order placement with exception handling."""
        logger.debug(f"Sending order request with params: {params}")
        try:
            response = self.client.futures_create_order(**params)
            logger.info(f"Order successfully placed. Response: {response}")
            return response
        except BinanceAPIException as e:
            logger.error(f"Binance API Error (Code {e.status_code}): {e.message}")
            raise
        except BinanceRequestException as e:
            logger.error(f"Binance Request Error: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error during order placement: {e}")
            raise