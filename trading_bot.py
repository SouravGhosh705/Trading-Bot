#!/usr/bin/env python3
"""
Simplified Trading Bot for Binance Futures Testnet
Author: Trading Bot Assistant
"""

import os
import logging
import json
import time
from datetime import datetime
from decimal import Decimal
from typing import Dict, Optional, Any
from binance import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from dotenv import load_dotenv
import colorama
from colorama import Fore, Style
from tabulate import tabulate

# Initialize colorama for Windows
colorama.init()

class BasicBot:
    """
    A simplified trading bot for Binance Futures Testnet
    """
    
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        """
        Initialize the trading bot
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
            testnet: Whether to use testnet (default: True)
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        
        # Setup logging
        self._setup_logging()
        
        # Initialize Binance client
        try:
            if testnet:
                self.client = Client(
                    api_key, 
                    api_secret, 
                    testnet=True,
                    tld='com'
                )
                # Set futures testnet base URL
                self.client.API_URL = 'https://testnet.binancefuture.com'
                self.logger.info("Connected to Binance Futures Testnet")
            else:
                self.client = Client(api_key, api_secret)
                self.logger.info("Connected to Binance Live Environment")
                
            # Test connection
            self._test_connection()
            
        except Exception as e:
            self.logger.error(f"Failed to initialize Binance client: {e}")
            raise
    
    def _setup_logging(self):
        """Setup structured logging for the bot"""
        # Create logs directory if it doesn't exist
        log_dir = os.path.join(os.path.dirname(__file__), 'logs')
        os.makedirs(log_dir, exist_ok=True)
        
        # Configure logging
        log_file = os.path.join(log_dir, f'trading_bot_{datetime.now().strftime("%Y%m%d")}.log')
        
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file),
                logging.StreamHandler()
            ]
        )
        
        self.logger = logging.getLogger(__name__)
    
    def _test_connection(self):
        """Test API connection and get account info"""
        try:
            account_info = self.client.futures_account()
            self.logger.info("Successfully connected to Binance API")
            self.logger.info(f"Account balance: {account_info.get('totalWalletBalance', 'N/A')} USDT")
            return True
        except Exception as e:
            self.logger.error(f"Connection test failed: {e}")
            return False
    
    def get_symbol_info(self, symbol: str) -> Dict[str, Any]:
        """
        Get trading symbol information
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            
        Returns:
            Dictionary containing symbol information
        """
        try:
            exchange_info = self.client.futures_exchange_info()
            for symbol_info in exchange_info['symbols']:
                if symbol_info['symbol'] == symbol.upper():
                    self.logger.info(f"Retrieved info for symbol: {symbol}")
                    return symbol_info
            
            raise ValueError(f"Symbol {symbol} not found")
            
        except Exception as e:
            self.logger.error(f"Error getting symbol info for {symbol}: {e}")
            raise
    
    def get_current_price(self, symbol: str) -> float:
        """
        Get current price for a symbol
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            
        Returns:
            Current price as float
        """
        try:
            ticker = self.client.futures_symbol_ticker(symbol=symbol.upper())
            price = float(ticker['price'])
            self.logger.info(f"Current price for {symbol}: {price}")
            return price
        except Exception as e:
            self.logger.error(f"Error getting current price for {symbol}: {e}")
            raise
    
    def place_market_order(self, symbol: str, side: str, quantity: float) -> Dict[str, Any]:
        """
        Place a market order
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            
        Returns:
            Order response dictionary
        """
        try:
            self.logger.info(f"Placing market order: {side} {quantity} {symbol}")
            
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type=Client.ORDER_TYPE_MARKET,
                quantity=quantity
            )
            
            self.logger.info(f"Market order placed successfully: {order}")
            self._log_order_details(order)
            return order
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API error placing market order: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Error placing market order: {e}")
            raise
    
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> Dict[str, Any]:
        """
        Place a limit order
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            price: Limit price
            
        Returns:
            Order response dictionary
        """
        try:
            self.logger.info(f"Placing limit order: {side} {quantity} {symbol} at {price}")
            
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type=Client.ORDER_TYPE_LIMIT,
                timeInForce=Client.TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=price
            )
            
            self.logger.info(f"Limit order placed successfully: {order}")
            self._log_order_details(order)
            return order
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API error placing limit order: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Error placing limit order: {e}")
            raise
    
    def place_stop_limit_order(self, symbol: str, side: str, quantity: float, 
                              price: float, stop_price: float) -> Dict[str, Any]:
        """
        Place a stop-limit order
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            price: Limit price
            stop_price: Stop trigger price
            
        Returns:
            Order response dictionary
        """
        try:
            self.logger.info(f"Placing stop-limit order: {side} {quantity} {symbol} at {price}, stop: {stop_price}")
            
            order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type=Client.ORDER_TYPE_STOP,
                timeInForce=Client.TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=price,
                stopPrice=stop_price
            )
            
            self.logger.info(f"Stop-limit order placed successfully: {order}")
            self._log_order_details(order)
            return order
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API error placing stop-limit order: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Error placing stop-limit order: {e}")
            raise
    
    def place_oco_order(self, symbol: str, side: str, quantity: float, 
                       price: float, stop_price: float, stop_limit_price: float) -> Dict[str, Any]:
        """
        Place an OCO (One-Cancels-Other) order
        
        Args:
            symbol: Trading pair symbol (e.g., 'BTCUSDT')
            side: Order side ('BUY' or 'SELL')
            quantity: Order quantity
            price: Limit order price
            stop_price: Stop loss trigger price
            stop_limit_price: Stop loss limit price
            
        Returns:
            OCO order response dictionary
        """
        try:
            self.logger.info(f"Placing OCO order: {side} {quantity} {symbol}")
            self.logger.info(f"Limit price: {price}, Stop price: {stop_price}, Stop limit: {stop_limit_price}")
            
            # OCO orders use the spot API method, but we'll create equivalent with two separate orders
            # First, place the limit order
            limit_order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type=Client.ORDER_TYPE_LIMIT,
                timeInForce=Client.TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=price
            )
            
            # Then place the stop order
            stop_order = self.client.futures_create_order(
                symbol=symbol.upper(),
                side=side.upper(),
                type=Client.ORDER_TYPE_STOP,
                timeInForce=Client.TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=stop_limit_price,
                stopPrice=stop_price
            )
            
            oco_result = {
                'orderListId': f"OCO_{limit_order['orderId']}_{stop_order['orderId']}",
                'limitOrder': limit_order,
                'stopOrder': stop_order,
                'symbol': symbol,
                'side': side,
                'quantity': quantity
            }
            
            self.logger.info(f"OCO order placed successfully: {oco_result}")
            self._log_oco_order_details(oco_result)
            return oco_result
            
        except BinanceAPIException as e:
            self.logger.error(f"Binance API error placing OCO order: {e}")
            raise
        except Exception as e:
            self.logger.error(f"Error placing OCO order: {e}")
            raise
    
    def get_account_balance(self) -> Dict[str, Any]:
        """
        Get account balance information
        
        Returns:
            Account balance dictionary
        """
        try:
            account = self.client.futures_account()
            balance_info = {
                'totalWalletBalance': account.get('totalWalletBalance'),
                'totalUnrealizedProfit': account.get('totalUnrealizedProfit'),
                'totalMarginBalance': account.get('totalMarginBalance'),
                'availableBalance': account.get('availableBalance')
            }
            
            self.logger.info(f"Retrieved account balance: {balance_info}")
            return balance_info
            
        except Exception as e:
            self.logger.error(f"Error getting account balance: {e}")
            raise
    
    def get_open_orders(self, symbol: Optional[str] = None) -> list:
        """
        Get open orders
        
        Args:
            symbol: Optional symbol to filter orders
            
        Returns:
            List of open orders
        """
        try:
            if symbol:
                orders = self.client.futures_get_open_orders(symbol=symbol.upper())
            else:
                orders = self.client.futures_get_open_orders()
            
            self.logger.info(f"Retrieved {len(orders)} open orders")
            return orders
            
        except Exception as e:
            self.logger.error(f"Error getting open orders: {e}")
            raise
    
    def cancel_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Cancel an existing order
        
        Args:
            symbol: Trading pair symbol
            order_id: Order ID to cancel
            
        Returns:
            Cancellation response dictionary
        """
        try:
            self.logger.info(f"Canceling order {order_id} for {symbol}")
            
            result = self.client.futures_cancel_order(
                symbol=symbol.upper(),
                orderId=order_id
            )
            
            self.logger.info(f"Order canceled successfully: {result}")
            return result
            
        except Exception as e:
            self.logger.error(f"Error canceling order {order_id}: {e}")
            raise
    
    def _log_order_details(self, order: Dict[str, Any]):
        """Log order details in a formatted way"""
        order_data = [
            ['Order ID', order.get('orderId')],
            ['Symbol', order.get('symbol')],
            ['Side', order.get('side')],
            ['Type', order.get('type')],
            ['Quantity', order.get('origQty')],
            ['Price', order.get('price', 'Market')],
            ['Status', order.get('status')],
            ['Time', datetime.fromtimestamp(order.get('transactTime', 0) / 1000)]
        ]
        
        print(f"\n{Fore.GREEN}Order Details:{Style.RESET_ALL}")
        print(tabulate(order_data, headers=['Field', 'Value'], tablefmt='grid'))
    
    def _log_oco_order_details(self, oco_order: Dict[str, Any]):
        """Log OCO order details in a formatted way"""
        limit_order = oco_order['limitOrder']
        stop_order = oco_order['stopOrder']
        
        print(f"\n{Fore.GREEN}OCO Order Details:{Style.RESET_ALL}")
        print(f"OCO List ID: {oco_order['orderListId']}")
        
        # Limit order details
        print(f"\n{Fore.CYAN}Limit Order:{Style.RESET_ALL}")
        limit_data = [
            ['Order ID', limit_order.get('orderId')],
            ['Type', 'LIMIT'],
            ['Price', limit_order.get('price')],
            ['Status', limit_order.get('status')]
        ]
        print(tabulate(limit_data, headers=['Field', 'Value'], tablefmt='grid'))
        
        # Stop order details
        print(f"\n{Fore.CYAN}Stop Order:{Style.RESET_ALL}")
        stop_data = [
            ['Order ID', stop_order.get('orderId')],
            ['Type', 'STOP'],
            ['Stop Price', stop_order.get('stopPrice')],
            ['Limit Price', stop_order.get('price')],
            ['Status', stop_order.get('status')]
        ]
        print(tabulate(stop_data, headers=['Field', 'Value'], tablefmt='grid'))
    
    def validate_symbol(self, symbol: str) -> bool:
        """
        Validate if symbol exists and is tradeable
        
        Args:
            symbol: Trading pair symbol
            
        Returns:
            True if valid, False otherwise
        """
        try:
            symbol_info = self.get_symbol_info(symbol)
            return symbol_info.get('status') == 'TRADING'
        except:
            return False
    
    def format_quantity(self, symbol: str, quantity: float) -> float:
        """
        Format quantity according to symbol precision
        
        Args:
            symbol: Trading pair symbol
            quantity: Raw quantity
            
        Returns:
            Formatted quantity
        """
        try:
            symbol_info = self.get_symbol_info(symbol)
            
            # Find LOT_SIZE filter to get step size
            for filter_info in symbol_info['filters']:
                if filter_info['filterType'] == 'LOT_SIZE':
                    step_size = float(filter_info['stepSize'])
                    precision = len(str(step_size).split('.')[-1].rstrip('0'))
                    return round(quantity, precision)
            
            return quantity
            
        except Exception as e:
            self.logger.warning(f"Could not format quantity for {symbol}: {e}")
            return quantity
    
    def format_price(self, symbol: str, price: float) -> float:
        """
        Format price according to symbol precision
        
        Args:
            symbol: Trading pair symbol
            price: Raw price
            
        Returns:
            Formatted price
        """
        try:
            symbol_info = self.get_symbol_info(symbol)
            
            # Find PRICE_FILTER to get tick size
            for filter_info in symbol_info['filters']:
                if filter_info['filterType'] == 'PRICE_FILTER':
                    tick_size = float(filter_info['tickSize'])
                    precision = len(str(tick_size).split('.')[-1].rstrip('0'))
                    return round(price, precision)
            
            return price
            
        except Exception as e:
            self.logger.warning(f"Could not format price for {symbol}: {e}")
            return price


def load_credentials() -> tuple:
    """
    Load API credentials from environment variables
    
    Returns:
        Tuple of (api_key, api_secret)
    """
    load_dotenv()
    
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    if not api_key or not api_secret:
        raise ValueError("API credentials not found in environment variables")
    
    return api_key, api_secret


if __name__ == "__main__":
    # Example usage
    print(f"{Fore.CYAN}Binance Futures Trading Bot{Style.RESET_ALL}")
    print("=" * 50)
    
    try:
        # Load credentials
        api_key, api_secret = load_credentials()
        
        # Initialize bot
        bot = BasicBot(api_key, api_secret, testnet=True)
        
        # Get account info
        balance = bot.get_account_balance()
        print(f"\n{Fore.GREEN}Account Balance:{Style.RESET_ALL}")
        print(f"Total Balance: {balance['totalWalletBalance']} USDT")
        print(f"Available Balance: {balance['availableBalance']} USDT")
        
        # Get current price
        symbol = "BTCUSDT"
        current_price = bot.get_current_price(symbol)
        print(f"\n{Fore.YELLOW}Current {symbol} Price: ${current_price:,.2f}{Style.RESET_ALL}")
        
    except Exception as e:
        print(f"{Fore.RED}Error: {e}{Style.RESET_ALL}")
