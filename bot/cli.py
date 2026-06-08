import argparse
import os
import sys
from dotenv import load_dotenv
from bot.client import BinanceFuturesClient
from bot.orders import execute_order
from bot.validators import ValidationError
from bot.logging_config import logger

def main():
    # Load environment variables from .env file
    load_dotenv()
    
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    
    parser.add_argument("--symbol", required=True, help="Trading pair symbol (e.g., BTCUSDT)")
    parser.add_argument("--side", required=True, choices=['BUY', 'SELL', 'buy', 'sell'], help="Order side")
    parser.add_argument("--type", required=True, choices=['MARKET', 'LIMIT', 'market', 'limit'], help="Order type")
    parser.add_argument("--quantity", required=True, type=float, help="Amount to trade")
    parser.add_argument("--price", type=float, help="Price (Required for LIMIT orders)", default=None)
    
    args = parser.parse_args()

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        print("❌ Error: API credentials not found. Please set BINANCE_API_KEY and BINANCE_API_SECRET in a .env file.")
        sys.exit(1)

    print("\n" + "="*40)
    print("📋 ORDER REQUEST SUMMARY")
    print("="*40)
    print(f"Symbol   : {args.symbol.upper()}")
    print(f"Side     : {args.side.upper()}")
    print(f"Type     : {args.type.upper()}")
    print(f"Quantity : {args.quantity}")
    if args.type.upper() == 'LIMIT':
        print(f"Price    : {args.price}")
    print("="*40 + "\n")

    try:
        # Initialize Client
        client = BinanceFuturesClient(api_key, api_secret)
        client.ping()
        
        # Execute Order
        print("⏳ Placing order...")
        response = execute_order(
            client=client,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
        
        # Success Output
        print("\n✅ SUCCESS: Order placed successfully!")
        print("-" * 40)
        print("📄 ORDER RESPONSE DETAILS")
        print("-" * 40)
        print(f"Order ID     : {response.get('orderId')}")
        print(f"Status       : {response.get('status')}")
        print(f"Executed Qty : {response.get('executedQty')}")
        if response.get('avgPrice'):
            print(f"Avg Price    : {response.get('avgPrice')}")
        print("-" * 40 + "\n")

    except ValidationError as e:
        print(f"\n❌ VALIDATION ERROR: {e}")
        logger.error(f"CLI Validation Error: {e}")
        sys.exit(1)
    except Exception as e:
        # Client handles logging the specific API/Network errors
        print(f"\n❌ FAILED: Unable to place order.")
        print(f"Reason: {e}")
        print("Check bot.log for more details.\n")
        sys.exit(1)

if __name__ == "__main__":
    main()