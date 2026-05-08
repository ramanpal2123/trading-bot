from .client import BinanceClient
from .validators import (
    validate_symbol, validate_side,
    validate_order_type, validate_quantity, validate_price
)
from .logging_config import logger

def place_order(symbol, side, order_type,
               quantity, price=None):
    try:
        # Validate inputs
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        order_type = validate_order_type(order_type)
        quantity = validate_quantity(quantity)
        price = validate_price(price, order_type)

        # Place order
        client = BinanceClient()
        response = client.place_order(
            symbol, side, order_type, quantity, price
        )
        return response

    except ValueError as e:
        logger.error(f"Validation error: {e}")
        raise
    except Exception as e:
        logger.error(f"Order failed: {e}")
        raise