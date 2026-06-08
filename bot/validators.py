class ValidationError(Exception):
    pass

def validate_order_input(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """Validates CLI inputs before attempting API calls."""
    if side.upper() not in ['BUY', 'SELL']:
        raise ValidationError("Side must be either 'BUY' or 'SELL'.")
    
    if order_type.upper() not in ['MARKET', 'LIMIT']:
        raise ValidationError("Order type must be either 'MARKET' or 'LIMIT'.")
    
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than 0.")
        
    if order_type.upper() == 'LIMIT' and (price is None or price <= 0):
        raise ValidationError("A positive price is required for LIMIT orders.")