#!/usr/bin/env python3
"""
Example usage of the Binance Trading Bot
This demonstrates how to use the bot programmatically
"""

from trading_bot import BasicBot, load_credentials
from validators import InputValidator, ValidationError
import time

def example_basic_usage():
    """Example of basic bot operations"""
    print("🤖 Binance Trading Bot - Example Usage")
    print("=" * 50)
    
    try:
        # Load credentials
        print("📡 Loading API credentials...")
        api_key, api_secret = load_credentials()
        
        # Initialize bot
        print("🔌 Connecting to Binance Testnet...")
        bot = BasicBot(api_key, api_secret, testnet=True)
        
        # Get account balance
        print("\n💰 Account Balance:")
        balance = bot.get_account_balance()
        print(f"Available Balance: {balance['availableBalance']} USDT")
        
        # Get current Bitcoin price
        print("\n📈 Current Market Prices:")
        btc_price = bot.get_current_price('BTCUSDT')
        eth_price = bot.get_current_price('ETHUSDT')
        print(f"BTC/USDT: ${btc_price:,.2f}")
        print(f"ETH/USDT: ${eth_price:,.2f}")
        
        # Example: Place a small limit order (won't execute at unrealistic price)
        print("\n📋 Placing Example Limit Order...")
        symbol = 'BTCUSDT'
        side = 'BUY'
        quantity = 0.001  # Small amount for testing
        price = btc_price * 0.8  # 20% below current price (unlikely to execute)
        
        print(f"Order: {side} {quantity} {symbol} at ${price:,.2f}")
        
        # Format according to symbol precision
        quantity = bot.format_quantity(symbol, quantity)
        price = bot.format_price(symbol, price)
        
        order = bot.place_limit_order(symbol, side, quantity, price)
        print(f"✅ Order placed! Order ID: {order['orderId']}")
        
        # Wait a moment
        print("\n⏳ Waiting 5 seconds...")
        time.sleep(5)
        
        # Check open orders
        print("\n📊 Open Orders:")
        open_orders = bot.get_open_orders(symbol)
        if open_orders:
            for order in open_orders:
                print(f"Order {order['orderId']}: {order['side']} {order['origQty']} {order['symbol']} at {order['price']}")
        else:
            print("No open orders")
        
        # Cancel the order
        if open_orders:
            print(f"\n❌ Cancelling order {order['orderId']}...")
            bot.cancel_order(symbol, order['orderId'])
            print("✅ Order cancelled successfully!")
        
        print("\n🎉 Example completed successfully!")
        
    except Exception as e:
        print(f"❌ Error: {e}")

def example_validation():
    """Example of input validation"""
    print("\n🔍 Input Validation Examples:")
    print("=" * 30)
    
    # Valid inputs
    try:
        symbol = InputValidator.validate_symbol("btcusdt")
        print(f"✅ Valid symbol: {symbol}")
        
        side = InputValidator.validate_side("buy")
        print(f"✅ Valid side: {side}")
        
        quantity = InputValidator.validate_quantity("0.001")
        print(f"✅ Valid quantity: {quantity}")
        
        price = InputValidator.validate_price("50000.50")
        print(f"✅ Valid price: {price}")
        
    except ValidationError as e:
        print(f"❌ Validation error: {e}")
    
    # Invalid inputs (will raise errors)
    print("\nTesting invalid inputs:")
    
    invalid_examples = [
        ("Invalid symbol", lambda: InputValidator.validate_symbol("INVALID")),
        ("Invalid side", lambda: InputValidator.validate_side("INVALID")),
        ("Invalid quantity", lambda: InputValidator.validate_quantity("-1")),
        ("Invalid price", lambda: InputValidator.validate_price("0")),
    ]
    
    for description, validator in invalid_examples:
        try:
            validator()
            print(f"❌ {description}: Should have failed!")
        except ValidationError as e:
            print(f"✅ {description}: Correctly caught - {e}")

def example_symbol_info():
    """Example of getting symbol information"""
    try:
        print("\n📊 Symbol Information Example:")
        print("=" * 35)
        
        # Load credentials and initialize bot
        api_key, api_secret = load_credentials()
        bot = BasicBot(api_key, api_secret, testnet=True)
        
        # Get symbol info for popular pairs
        symbols = ['BTCUSDT', 'ETHUSDT', 'ADAUSDT']
        
        for symbol in symbols:
            print(f"\n{symbol}:")
            try:
                info = bot.get_symbol_info(symbol)
                price = bot.get_current_price(symbol)
                
                print(f"  Status: {info['status']}")
                print(f"  Current Price: ${price:,.2f}")
                
                # Find precision info
                for filter_info in info['filters']:
                    if filter_info['filterType'] == 'LOT_SIZE':
                        print(f"  Min Quantity: {filter_info['minQty']}")
                        print(f"  Step Size: {filter_info['stepSize']}")
                        break
                        
            except Exception as e:
                print(f"  ❌ Error: {e}")
    
    except Exception as e:
        print(f"❌ Failed to get symbol info: {e}")

if __name__ == "__main__":
    print("🚀 Binance Trading Bot - Example Scripts")
    print("=" * 50)
    
    # Run examples
    example_basic_usage()
    example_validation()
    example_symbol_info()
    
    print(f"\n🎯 Ready to start trading!")
    print(f"💡 Run 'python cli.py' for the interactive interface")
    print(f"📖 Check README.md for full documentation")
