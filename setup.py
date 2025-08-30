#!/usr/bin/env python3
"""
Setup script for the Binance Trading Bot
Helps users configure their environment and credentials
"""

import os
import sys
from pathlib import Path
import colorama
from colorama import Fore, Style

# Initialize colorama for Windows
colorama.init()

def display_banner():
    """Display setup banner"""
    banner = f"""
{Fore.CYAN}╔════════════════════════════════════════════════════════╗
║            BINANCE TRADING BOT SETUP WIZARD            ║
║                   TESTNET VERSION                      ║
╚════════════════════════════════════════════════════════╝{Style.RESET_ALL}

{Fore.YELLOW}This wizard will help you set up the trading bot environment{Style.RESET_ALL}
"""
    print(banner)

def check_python_version():
    """Check if Python version is compatible"""
    print(f"{Fore.CYAN}Checking Python version...{Style.RESET_ALL}")
    
    if sys.version_info < (3, 7):
        print(f"{Fore.RED}❌ Python 3.7 or higher is required{Style.RESET_ALL}")
        print(f"Current version: {sys.version}")
        return False
    
    print(f"{Fore.GREEN}✅ Python {sys.version.split()[0]} detected{Style.RESET_ALL}")
    return True

def install_dependencies():
    """Install required dependencies"""
    print(f"\n{Fore.CYAN}Installing dependencies...{Style.RESET_ALL}")
    
    try:
        import subprocess
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"{Fore.GREEN}✅ Dependencies installed successfully{Style.RESET_ALL}")
            return True
        else:
            print(f"{Fore.RED}❌ Failed to install dependencies{Style.RESET_ALL}")
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"{Fore.RED}❌ Error installing dependencies: {e}{Style.RESET_ALL}")
        return False

def setup_credentials():
    """Setup API credentials"""
    print(f"\n{Fore.CYAN}Setting up API credentials...{Style.RESET_ALL}")
    
    # Check if .env already exists
    if os.path.exists('.env'):
        overwrite = input(f"{Fore.YELLOW}.env file already exists. Overwrite? (y/N): {Style.RESET_ALL}").strip().lower()
        if overwrite != 'y':
            print(f"{Fore.YELLOW}Keeping existing .env file{Style.RESET_ALL}")
            return True
    
    print(f"\n{Fore.YELLOW}You need Binance Futures Testnet API credentials:{Style.RESET_ALL}")
    print("1. Go to: https://testnet.binancefuture.com/")
    print("2. Log in with your Binance account")
    print("3. Go to API Management")
    print("4. Create a new API key with 'Futures' permissions")
    print("5. Copy the API Key and Secret Key")
    
    print(f"\n{Fore.CYAN}Enter your credentials:{Style.RESET_ALL}")
    
    api_key = input("Binance API Key: ").strip()
    if not api_key:
        print(f"{Fore.RED}❌ API Key cannot be empty{Style.RESET_ALL}")
        return False
    
    api_secret = input("Binance API Secret: ").strip()
    if not api_secret:
        print(f"{Fore.RED}❌ API Secret cannot be empty{Style.RESET_ALL}")
        return False
    
    # Create .env file
    try:
        with open('.env', 'w') as f:
            f.write(f"# Binance Testnet API Credentials\n")
            f.write(f"BINANCE_API_KEY={api_key}\n")
            f.write(f"BINANCE_API_SECRET={api_secret}\n")
            f.write(f"\n# Trading Configuration\n")
            f.write(f"DEFAULT_SYMBOL=BTCUSDT\n")
            f.write(f"DEFAULT_QUANTITY=0.001\n")
        
        print(f"{Fore.GREEN}✅ Credentials saved to .env file{Style.RESET_ALL}")
        return True
        
    except Exception as e:
        print(f"{Fore.RED}❌ Error saving credentials: {e}{Style.RESET_ALL}")
        return False

def test_connection():
    """Test connection to Binance Testnet"""
    print(f"\n{Fore.CYAN}Testing connection to Binance Testnet...{Style.RESET_ALL}")
    
    try:
        from trading_bot import BasicBot, load_credentials
        
        # Load credentials
        api_key, api_secret = load_credentials()
        
        # Initialize bot
        bot = BasicBot(api_key, api_secret, testnet=True)
        
        # Get account info
        balance = bot.get_account_balance()
        
        print(f"{Fore.GREEN}✅ Connection successful!{Style.RESET_ALL}")
        print(f"Account Balance: {balance['totalWalletBalance']} USDT")
        
        # Test price fetching
        price = bot.get_current_price('BTCUSDT')
        print(f"Current BTC Price: ${price:,.2f}")
        
        return True
        
    except Exception as e:
        print(f"{Fore.RED}❌ Connection failed: {e}{Style.RESET_ALL}")
        
        # Common solutions
        print(f"\n{Fore.YELLOW}Troubleshooting:{Style.RESET_ALL}")
        print("• Verify your API credentials are correct")
        print("• Ensure API key has 'Futures' permissions enabled")
        print("• Check your internet connection")
        print("• Make sure you're using Testnet credentials (not live)")
        
        return False

def create_logs_directory():
    """Create logs directory"""
    print(f"\n{Fore.CYAN}Creating logs directory...{Style.RESET_ALL}")
    
    try:
        os.makedirs('logs', exist_ok=True)
        print(f"{Fore.GREEN}✅ Logs directory created{Style.RESET_ALL}")
        return True
    except Exception as e:
        print(f"{Fore.RED}❌ Error creating logs directory: {e}{Style.RESET_ALL}")
        return False

def display_next_steps():
    """Display next steps for the user"""
    print(f"\n{Fore.GREEN}🎉 Setup completed successfully!{Style.RESET_ALL}")
    print(f"\n{Fore.CYAN}Next steps:{Style.RESET_ALL}")
    print("1. Fund your testnet account:")
    print("   • Go to https://testnet.binancefuture.com/")
    print("   • Use the faucet to get test USDT")
    print("")
    print("2. Start trading:")
    print(f"   • Run: {Fore.YELLOW}python cli.py{Style.RESET_ALL}")
    print("   • Or: python example_usage.py (for examples)")
    print("")
    print("3. Read documentation:")
    print("   • Check README.md for detailed instructions")
    print("   • Review logs/ directory for trading activity")
    print("")
    print(f"{Fore.YELLOW}⚠️  Remember: This is testnet - no real money involved!{Style.RESET_ALL}")

def main():
    """Main setup function"""
    display_banner()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print(f"\n{Fore.RED}❌ Setup failed at dependency installation{Style.RESET_ALL}")
        sys.exit(1)
    
    # Setup credentials
    if not setup_credentials():
        print(f"\n{Fore.RED}❌ Setup failed at credential configuration{Style.RESET_ALL}")
        sys.exit(1)
    
    # Create logs directory
    if not create_logs_directory():
        print(f"\n{Fore.RED}❌ Setup failed at logs directory creation{Style.RESET_ALL}")
        sys.exit(1)
    
    # Test connection
    if not test_connection():
        print(f"\n{Fore.RED}❌ Setup completed but connection test failed{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}You can still use the bot, but check your credentials{Style.RESET_ALL}")
    
    # Display next steps
    display_next_steps()

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Setup cancelled by user{Style.RESET_ALL}")
    except Exception as e:
        print(f"\n{Fore.RED}❌ Unexpected error during setup: {e}{Style.RESET_ALL}")
