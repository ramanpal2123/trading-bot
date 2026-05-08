def validate_symbol(symbol):
    valid_symbols = ['BTCUSDT', 'ETHUSDT', 'BNBUSDT']
    if symbol.upper() not in valid_symbols:
        raise ValueError(f"Invalid symbol. Choose from: {valid_symbols}")
    return symbol.upper()

def validate_side(side):
    if side.upper() not in ['BUY', 'SELL']:
        raise ValueError("Side must be BUY or SELL")
    return side.upper()

def validate_order_type(order_type):
    if order_type.upper() not in ['MARKET', 'LIMIT']:
        raise ValueError("Order type must be MARKET or LIMIT")
    return order_type.upper()

def validate_quantity(quantity):
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError("Quantity must be greater than 0")
        return qty
    except ValueError:
        raise ValueError("Invalid quantity")

def validate_price(price, order_type):
    if order_type == 'LIMIT':
        try:
            p = float(price)
            if p <= 0:
                raise ValueError("Price must be greater than 0")
            return p
        except (ValueError, TypeError):
            raise ValueError("Price is required for LIMIT orders")
    return None