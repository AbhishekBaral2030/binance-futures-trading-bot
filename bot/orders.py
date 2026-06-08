from bot.client import BinanceFuturesClient
from bot.validators import validate_order_input, ValidationError
from bot.logging_config import logger

def execute_order(client: BinanceFuturesClient, symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """Business logic for constructing and executing the order."""
    
    # 1. Validate Input
    validate_order_input(symbol, side, order_type, quantity, price)
    
    # 2. Construct Order Parameters
    params = {
        'symbol': symbol.upper(),
        'side': side.upper(),
        'type': order_type.upper(),
        'quantity': quantity
    }
    
    if order_type.upper() == 'LIMIT':
        params['price'] = price
        params['timeInForce'] = 'GTC' # Good Till Cancelled is required for Limit orders

    # 3. Execute
    return client.place_futures_order(**params)