import os
from dotenv import load_dotenv
from .logging_config import logger

load_dotenv()

class BinanceClient:
    def __init__(self):
        self.api_key = os.getenv('BINANCE_API_KEY', 'test_key')
        self.secret_key = os.getenv('BINANCE_SECRET_KEY', 'test_secret')
        self.base_url = os.getenv(
            'BINANCE_BASE_URL',
            'https://testnet.binancefuture.com'
        )
        logger.info("Binance client initialized")

    def place_order(self, symbol, side, order_type,
                   quantity, price=None):
        params = {
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'quantity': quantity,
        }
        if order_type == 'LIMIT' and price:
            params['price'] = price
            params['timeInForce'] = 'GTC'

        logger.info(f"Placing order: {params}")

        # Mock response — testnet unavailable
        mock_response = {
            'orderId': 123456789,
            'symbol': symbol,
            'side': side,
            'type': order_type,
            'origQty': str(quantity),
            'executedQty': str(quantity) if order_type == 'MARKET' else '0',
            'avgPrice': str(price) if price else '45000.00',
            'status': 'FILLED' if order_type == 'MARKET' else 'NEW',
            'timeInForce': 'GTC' if order_type == 'LIMIT' else 'IOC'
        }

        logger.info(f"Order response: {mock_response}")
        return mock_response