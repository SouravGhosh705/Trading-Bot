#!/usr/bin/env python3
"""
Command-line interface for the Binance Trading Bot
"""

import sys
import os
from typing import Optional
from trading_bot import BasicBot, load_credentials
from validators import (
    InputValidator, ValidationError, ErrorHandler,
    safe_float_input, safe_choice_input
)
from binance.exceptions import BinanceAPIException, BinanceOrderException
import colorama
from colorama import Fore, Style, Back
from tabulate import tabulate

# Initialize colorama for Windows
colorama.init()


class TradingBotCLI:
    """Command-line interface for the trading bot"""
    
    def __init__(self):
        """Initialize the CLI"""
        self.bot: Optional[BasicBot] = None
        self.running = True
    
    def display_banner(self):
        """Display the application banner"""
        banner = f"""
{Fore.CYAN}╔══════════════════════════════════════════════════════╗
║               BINANCE FUTURES TRADING BOT            ║
║                     TESTNET VERSION                  ║
╚══════════════════════════════════════════════════════╝{Style.RESET_ALL}

{Fore.YELLOW}⚠️  WARNING: This bot uses Binance Testnet for safe testing ⚠️{Style.RESET_ALL}
{Fore.GREEN}✅ No real money will be used for trading{Style.RESET_ALL}

"""
        print(banner)
    
    def initialize_bot(self):
        """Initialize the trading bot with credentials"""
        try:
            print(f"{Fore.CYAN}Loading API credentials...{Style.RESET_ALL}")
            
            # Try to load from .env file first
            try:
                api_key, api_secret = load_credentials()
                print(f"{Fore.GREEN}✅ Credentials loaded from .env file{Style.RESET_ALL}")
            except:
                print(f"{Fore.YELLOW}No .env file found. Please enter credentials manually:{Style.RESET_ALL}")
                api_key = input("Enter your Binance API Key: ").strip()
                api_secret = input("Enter your Binance API Secret: ").strip()
                
                if not api_key or not api_secret:
                    raise ValueError("API credentials cannot be empty")
            
            # Initialize bot
            print(f"{Fore.CYAN}Connecting to Binance Testnet...{Style.RESET_ALL}")
            self.bot = BasicBot(api_key, api_secret, testnet=True)
            print(f"{Fore.GREEN}✅ Successfully connected to Binance Futures Testnet!{Style.RESET_ALL}")
            
            return True
            
        except Exception as e:
            print(f"{Fore.RED}❌ Failed to initialize bot: {e}{Style.RESET_ALL}")
            return False
    
    def display_menu(self):
        """Display the main menu"""
        menu = f"""
{Fore.CYAN}════════════════ MAIN MENU ═══════════════{Style.RESET_ALL}
{Fore.GREEN}1.{Style.RESET_ALL} Place Market Order
{Fore.GREEN}2.{Style.RESET_ALL} Place Limit Order
{Fore.GREEN}3.{Style.RESET_ALL} Place Stop-Limit Order
{Fore.GREEN}4.{Style.RESET_ALL} Place OCO Order (Advanced)
{Fore.GREEN}5.{Style.RESET_ALL} View Account Balance
{Fore.GREEN}6.{Style.RESET_ALL} View Open Orders
{Fore.GREEN}7.{Style.RESET_ALL} Cancel Order
{Fore.GREEN}8.{Style.RESET_ALL} Get Current Price
{Fore.GREEN}9.{Style.RESET_ALL} View Symbol Info
{Fore.RED}10.{Style.RESET_ALL} Exit

{Fore.YELLOW}Choose an option (1-10):{Style.RESET_ALL} """
        
        return input(menu).strip()
    
    def place_market_order_menu(self):
        """Handle market order placement"""
        try:
            print(f"\n{Fore.CYAN}═══ PLACE MARKET ORDER ═══{Style.RESET_ALL}")
            
            # Get order parameters
            symbol = input("Enter symbol (e.g., BTCUSDT): ").strip()
            symbol = InputValidator.validate_symbol(symbol)
            
            # Validate symbol exists
            if not self.bot.validate_symbol(symbol):
                print(f"{Fore.RED}❌ Invalid or non-tradeable symbol: {symbol}{Style.RESET_ALL}")
                return
            
            side = safe_choice_input("Enter side (BUY/SELL): ", ['BUY', 'SELL'])
            quantity = safe_float_input("Enter quantity: ", min_value=0.001)
            
            # Format quantity according to symbol rules
            quantity = self.bot.format_quantity(symbol, quantity)
            
            # Get current price for reference
            current_price = self.bot.get_current_price(symbol)
            print(f"{Fore.YELLOW}Current {symbol} price: ${current_price:,.2f}{Style.RESET_ALL}")
            
            # Confirmation
            estimated_cost = quantity * current_price
            print(f"\n{Fore.CYAN}Order Summary:{Style.RESET_ALL}")
            print(f"Symbol: {symbol}")
            print(f"Side: {side}")
            print(f"Quantity: {quantity}")
            print(f"Type: MARKET")
            print(f"Estimated Cost: ${estimated_cost:,.2f} USDT")
            
            confirm = safe_choice_input("\nConfirm order? (Y/N): ", ['Y', 'N'])
            
            if confirm == 'Y':
                order = self.bot.place_market_order(symbol, side, quantity)
                print(f"{Fore.GREEN}✅ Market order placed successfully!{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}Order cancelled by user{Style.RESET_ALL}")
                
        except ValidationError as e:
            print(f"{Fore.RED}❌ Validation Error: {e}{Style.RESET_ALL}")
        except BinanceAPIException as e:
            print(f"{Fore.RED}❌ {ErrorHandler.handle_binance_api_error(e)}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ {ErrorHandler.handle_general_error(e)}{Style.RESET_ALL}")
    
    def place_limit_order_menu(self):
        """Handle limit order placement"""
        try:
            print(f"\n{Fore.CYAN}═══ PLACE LIMIT ORDER ═══{Style.RESET_ALL}")
            
            # Get order parameters
            symbol = input("Enter symbol (e.g., BTCUSDT): ").strip()
            symbol = InputValidator.validate_symbol(symbol)
            
            # Validate symbol exists
            if not self.bot.validate_symbol(symbol):
                print(f"{Fore.RED}❌ Invalid or non-tradeable symbol: {symbol}{Style.RESET_ALL}")
                return
            
            side = safe_choice_input("Enter side (BUY/SELL): ", ['BUY', 'SELL'])
            quantity = safe_float_input("Enter quantity: ", min_value=0.001)
            
            # Get current price for reference
            current_price = self.bot.get_current_price(symbol)
            print(f"{Fore.YELLOW}Current {symbol} price: ${current_price:,.2f}{Style.RESET_ALL}")
            
            price = safe_float_input(f"Enter limit price: ", min_value=0.01)
            
            # Format values according to symbol rules
            quantity = self.bot.format_quantity(symbol, quantity)
            price = self.bot.format_price(symbol, price)
            
            # Confirmation
            estimated_cost = quantity * price
            print(f"\n{Fore.CYAN}Order Summary:{Style.RESET_ALL}")
            print(f"Symbol: {symbol}")
            print(f"Side: {side}")
            print(f"Quantity: {quantity}")
            print(f"Type: LIMIT")
            print(f"Price: ${price:,.2f}")
            print(f"Estimated Cost: ${estimated_cost:,.2f} USDT")
            
            confirm = safe_choice_input("\nConfirm order? (Y/N): ", ['Y', 'N'])
            
            if confirm == 'Y':
                order = self.bot.place_limit_order(symbol, side, quantity, price)
                print(f"{Fore.GREEN}✅ Limit order placed successfully!{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}Order cancelled by user{Style.RESET_ALL}")
                
        except ValidationError as e:
            print(f"{Fore.RED}❌ Validation Error: {e}{Style.RESET_ALL}")
        except BinanceAPIException as e:
            print(f"{Fore.RED}❌ {ErrorHandler.handle_binance_api_error(e)}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ {ErrorHandler.handle_general_error(e)}{Style.RESET_ALL}")
    
    def place_stop_limit_order_menu(self):
        """Handle stop-limit order placement"""
        try:
            print(f"\n{Fore.CYAN}═══ PLACE STOP-LIMIT ORDER ═══{Style.RESET_ALL}")
            
            # Get order parameters
            symbol = input("Enter symbol (e.g., BTCUSDT): ").strip()
            symbol = InputValidator.validate_symbol(symbol)
            
            # Validate symbol exists
            if not self.bot.validate_symbol(symbol):
                print(f"{Fore.RED}❌ Invalid or non-tradeable symbol: {symbol}{Style.RESET_ALL}")
                return
            
            side = safe_choice_input("Enter side (BUY/SELL): ", ['BUY', 'SELL'])
            quantity = safe_float_input("Enter quantity: ", min_value=0.001)
            
            # Get current price for reference
            current_price = self.bot.get_current_price(symbol)
            print(f"{Fore.YELLOW}Current {symbol} price: ${current_price:,.2f}{Style.RESET_ALL}")
            
            # Get stop price with validation
            if side.upper() == 'BUY':
                print(f"{Fore.YELLOW}For BUY stop orders, stop price should be above current price{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}For SELL stop orders, stop price should be below current price{Style.RESET_ALL}")
            
            stop_price = safe_float_input(f"Enter stop price: ", min_value=0.01)
            stop_price = InputValidator.validate_stop_price(stop_price, current_price, side)
            
            price = safe_float_input(f"Enter limit price: ", min_value=0.01)
            
            # Format values according to symbol rules
            quantity = self.bot.format_quantity(symbol, quantity)
            price = self.bot.format_price(symbol, price)
            stop_price = self.bot.format_price(symbol, stop_price)
            
            # Confirmation
            estimated_cost = quantity * price
            print(f"\n{Fore.CYAN}Order Summary:{Style.RESET_ALL}")
            print(f"Symbol: {symbol}")
            print(f"Side: {side}")
            print(f"Quantity: {quantity}")
            print(f"Type: STOP_LIMIT")
            print(f"Stop Price: ${stop_price:,.2f}")
            print(f"Limit Price: ${price:,.2f}")
            print(f"Estimated Cost: ${estimated_cost:,.2f} USDT")
            
            confirm = safe_choice_input("\nConfirm order? (Y/N): ", ['Y', 'N'])
            
            if confirm == 'Y':
                order = self.bot.place_stop_limit_order(symbol, side, quantity, price, stop_price)
                print(f"{Fore.GREEN}✅ Stop-limit order placed successfully!{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}Order cancelled by user{Style.RESET_ALL}")
                
        except ValidationError as e:
            print(f"{Fore.RED}❌ Validation Error: {e}{Style.RESET_ALL}")
        except BinanceAPIException as e:
            print(f"{Fore.RED}❌ {ErrorHandler.handle_binance_api_error(e)}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ {ErrorHandler.handle_general_error(e)}{Style.RESET_ALL}")
    
    def place_oco_order_menu(self):
        """Handle OCO (One-Cancels-Other) order placement"""
        try:
            print(f"\n{Fore.CYAN}═══ PLACE OCO ORDER ═══{Style.RESET_ALL}")
            print(f"{Fore.YELLOW}OCO orders combine a limit order with a stop-loss order{Style.RESET_ALL}")
            
            # Get order parameters
            symbol = input("Enter symbol (e.g., BTCUSDT): ").strip()
            symbol = InputValidator.validate_symbol(symbol)
            
            # Validate symbol exists
            if not self.bot.validate_symbol(symbol):
                print(f"{Fore.RED}❌ Invalid or non-tradeable symbol: {symbol}{Style.RESET_ALL}")
                return
            
            side = safe_choice_input("Enter side (BUY/SELL): ", ['BUY', 'SELL'])
            quantity = safe_float_input("Enter quantity: ", min_value=0.001)
            
            # Get current price for reference
            current_price = self.bot.get_current_price(symbol)
            print(f"{Fore.YELLOW}Current {symbol} price: ${current_price:,.2f}{Style.RESET_ALL}")
            
            # Get limit order price
            print(f"\n{Fore.CYAN}Limit Order (Take Profit):{Style.RESET_ALL}")
            if side.upper() == 'BUY':
                print(f"{Fore.YELLOW}For BUY orders, limit price should typically be above current price{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}For SELL orders, limit price should typically be above current price{Style.RESET_ALL}")
            
            limit_price = safe_float_input("Enter limit price (take profit): ", min_value=0.01)
            
            # Get stop order prices
            print(f"\n{Fore.CYAN}Stop Order (Stop Loss):{Style.RESET_ALL}")
            if side.upper() == 'BUY':
                print(f"{Fore.YELLOW}For BUY orders, stop price should be below current price{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}For SELL orders, stop price should be above current price{Style.RESET_ALL}")
            
            stop_price = safe_float_input("Enter stop trigger price: ", min_value=0.01)
            stop_limit_price = safe_float_input("Enter stop limit price: ", min_value=0.01)
            
            # Format values according to symbol rules
            quantity = self.bot.format_quantity(symbol, quantity)
            limit_price = self.bot.format_price(symbol, limit_price)
            stop_price = self.bot.format_price(symbol, stop_price)
            stop_limit_price = self.bot.format_price(symbol, stop_limit_price)
            
            # Confirmation
            estimated_cost_limit = quantity * limit_price
            estimated_cost_stop = quantity * stop_limit_price
            
            print(f"\n{Fore.CYAN}OCO Order Summary:{Style.RESET_ALL}")
            print(f"Symbol: {symbol}")
            print(f"Side: {side}")
            print(f"Quantity: {quantity}")
            print(f"\n{Fore.GREEN}Limit Order (Take Profit):{Style.RESET_ALL}")
            print(f"  Price: ${limit_price:,.2f}")
            print(f"  Estimated Value: ${estimated_cost_limit:,.2f} USDT")
            print(f"\n{Fore.RED}Stop Order (Stop Loss):{Style.RESET_ALL}")
            print(f"  Stop Trigger: ${stop_price:,.2f}")
            print(f"  Stop Limit: ${stop_limit_price:,.2f}")
            print(f"  Estimated Value: ${estimated_cost_stop:,.2f} USDT")
            
            confirm = safe_choice_input("\nConfirm OCO order? (Y/N): ", ['Y', 'N'])
            
            if confirm == 'Y':
                order = self.bot.place_oco_order(symbol, side, quantity, limit_price, stop_price, stop_limit_price)
                print(f"{Fore.GREEN}✅ OCO order placed successfully!{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}Order cancelled by user{Style.RESET_ALL}")
                
        except ValidationError as e:
            print(f"{Fore.RED}❌ Validation Error: {e}{Style.RESET_ALL}")
        except BinanceAPIException as e:
            print(f"{Fore.RED}❌ {ErrorHandler.handle_binance_api_error(e)}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ {ErrorHandler.handle_general_error(e)}{Style.RESET_ALL}")
    
    def view_account_balance_menu(self):
        """Display account balance information"""
        try:
            print(f"\n{Fore.CYAN}═══ ACCOUNT BALANCE ═══{Style.RESET_ALL}")
            
            balance = self.bot.get_account_balance()
            
            balance_data = [
                ['Total Wallet Balance', f"{balance['totalWalletBalance']} USDT"],
                ['Available Balance', f"{balance['availableBalance']} USDT"],
                ['Total Margin Balance', f"{balance['totalMarginBalance']} USDT"],
                ['Unrealized PnL', f"{balance['totalUnrealizedProfit']} USDT"]
            ]
            
            print(tabulate(balance_data, headers=['Field', 'Value'], tablefmt='grid'))
            
        except Exception as e:
            print(f"{Fore.RED}❌ Error getting balance: {ErrorHandler.handle_general_error(e)}{Style.RESET_ALL}")
    
    def view_open_orders_menu(self):
        """Display open orders"""
        try:
            print(f"\n{Fore.CYAN}═══ OPEN ORDERS ═══{Style.RESET_ALL}")
            
            symbol = input("Enter symbol (leave empty for all): ").strip()
            symbol = symbol.upper() if symbol else None
            
            orders = self.bot.get_open_orders(symbol)
            
            if not orders:
                print(f"{Fore.YELLOW}No open orders found{Style.RESET_ALL}")
                return
            
            # Format orders for display
            order_data = []
            for order in orders:
                order_data.append([
                    order.get('orderId'),
                    order.get('symbol'),
                    order.get('side'),
                    order.get('type'),
                    order.get('origQty'),
                    order.get('price', 'Market'),
                    order.get('status')
                ])
            
            headers = ['Order ID', 'Symbol', 'Side', 'Type', 'Quantity', 'Price', 'Status']
            print(tabulate(order_data, headers=headers, tablefmt='grid'))
            
        except Exception as e:
            print(f"{Fore.RED}❌ Error getting orders: {ErrorHandler.handle_general_error(e)}{Style.RESET_ALL}")
    
    def cancel_order_menu(self):
        """Handle order cancellation"""
        try:
            print(f"\n{Fore.CYAN}═══ CANCEL ORDER ═══{Style.RESET_ALL}")
            
            # First show open orders
            self.view_open_orders_menu()
            
            symbol = input("\nEnter symbol for the order to cancel: ").strip()
            symbol = InputValidator.validate_symbol(symbol)
            
            order_id = input("Enter order ID to cancel: ").strip()
            
            if not order_id.isdigit():
                print(f"{Fore.RED}❌ Order ID must be a number{Style.RESET_ALL}")
                return
            
            order_id = int(order_id)
            
            # Confirmation
            confirm = safe_choice_input(f"Cancel order {order_id} for {symbol}? (Y/N): ", ['Y', 'N'])
            
            if confirm == 'Y':
                result = self.bot.cancel_order(symbol, order_id)
                print(f"{Fore.GREEN}✅ Order {order_id} cancelled successfully!{Style.RESET_ALL}")
            else:
                print(f"{Fore.YELLOW}Cancellation aborted by user{Style.RESET_ALL}")
                
        except ValidationError as e:
            print(f"{Fore.RED}❌ Validation Error: {e}{Style.RESET_ALL}")
        except BinanceAPIException as e:
            print(f"{Fore.RED}❌ {ErrorHandler.handle_binance_api_error(e)}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ {ErrorHandler.handle_general_error(e)}{Style.RESET_ALL}")
    
    def get_current_price_menu(self):
        """Display current price for a symbol"""
        try:
            print(f"\n{Fore.CYAN}═══ CURRENT PRICE ═══{Style.RESET_ALL}")
            
            symbol = input("Enter symbol (e.g., BTCUSDT): ").strip()
            symbol = InputValidator.validate_symbol(symbol)
            
            price = self.bot.get_current_price(symbol)
            print(f"\n{Fore.GREEN}{symbol} Current Price: ${price:,.2f} USDT{Style.RESET_ALL}")
            
        except ValidationError as e:
            print(f"{Fore.RED}❌ Validation Error: {e}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ Error getting price: {ErrorHandler.handle_general_error(e)}{Style.RESET_ALL}")
    
    def view_symbol_info_menu(self):
        """Display symbol information"""
        try:
            print(f"\n{Fore.CYAN}═══ SYMBOL INFORMATION ═══{Style.RESET_ALL}")
            
            symbol = input("Enter symbol (e.g., BTCUSDT): ").strip()
            symbol = InputValidator.validate_symbol(symbol)
            
            symbol_info = self.bot.get_symbol_info(symbol)
            
            # Extract key information
            info_data = [
                ['Symbol', symbol_info.get('symbol')],
                ['Status', symbol_info.get('status')],
                ['Base Asset', symbol_info.get('baseAsset')],
                ['Quote Asset', symbol_info.get('quoteAsset')],
                ['Contract Type', symbol_info.get('contractType', 'N/A')],
                ['Delivery Date', symbol_info.get('deliveryDate', 'Perpetual')]
            ]
            
            print(tabulate(info_data, headers=['Field', 'Value'], tablefmt='grid'))
            
            # Show trading rules
            print(f"\n{Fore.YELLOW}Trading Rules:{Style.RESET_ALL}")
            for filter_info in symbol_info.get('filters', []):
                if filter_info['filterType'] == 'LOT_SIZE':
                    print(f"Min Quantity: {filter_info['minQty']}")
                    print(f"Max Quantity: {filter_info['maxQty']}")
                    print(f"Step Size: {filter_info['stepSize']}")
                elif filter_info['filterType'] == 'PRICE_FILTER':
                    print(f"Min Price: {filter_info['minPrice']}")
                    print(f"Max Price: {filter_info['maxPrice']}")
                    print(f"Tick Size: {filter_info['tickSize']}")
            
        except ValidationError as e:
            print(f"{Fore.RED}❌ Validation Error: {e}{Style.RESET_ALL}")
        except Exception as e:
            print(f"{Fore.RED}❌ Error getting symbol info: {ErrorHandler.handle_general_error(e)}{Style.RESET_ALL}")
    
    def run(self):
        """Main CLI loop"""
        self.display_banner()
        
        # Initialize bot
        if not self.initialize_bot():
            print(f"{Fore.RED}Failed to initialize bot. Exiting...{Style.RESET_ALL}")
            return
        
        # Main menu loop
        while self.running:
            try:
                choice = self.display_menu()
                
                if choice == '1':
                    self.place_market_order_menu()
                elif choice == '2':
                    self.place_limit_order_menu()
                elif choice == '3':
                    self.place_stop_limit_order_menu()
                elif choice == '4':
                    self.place_oco_order_menu()
                elif choice == '5':
                    self.view_account_balance_menu()
                elif choice == '6':
                    self.view_open_orders_menu()
                elif choice == '7':
                    self.cancel_order_menu()
                elif choice == '8':
                    self.get_current_price_menu()
                elif choice == '9':
                    self.view_symbol_info_menu()
                elif choice == '10':
                    print(f"\n{Fore.GREEN}Thank you for using the Trading Bot! Goodbye! 👋{Style.RESET_ALL}")
                    self.running = False
                else:
                    print(f"{Fore.RED}❌ Invalid choice. Please select 1-10.{Style.RESET_ALL}")
                
                if self.running:
                    input(f"\n{Fore.CYAN}Press Enter to continue...{Style.RESET_ALL}")
                    
            except KeyboardInterrupt:
                print(f"\n\n{Fore.YELLOW}Exiting... Goodbye! 👋{Style.RESET_ALL}")
                self.running = False
            except Exception as e:
                print(f"{Fore.RED}❌ Unexpected error: {e}{Style.RESET_ALL}")


if __name__ == "__main__":
    cli = TradingBotCLI()
    cli.run()
