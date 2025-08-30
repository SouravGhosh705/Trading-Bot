# Binance Futures Trading Bot

A simplified yet robust trading bot for Binance Futures Testnet built with Python. This bot provides a safe environment to test trading strategies without risking real money.

<img width="1920" height="1080" alt="Screenshot (45)" src="https://github.com/user-attachments/assets/d20c823c-6857-477d-9ea8-0ec85250952f" />


## ⚠️ Important Notice

**This bot is designed for educational and testing purposes only. It connects to Binance Futures Testnet where no real money is involved.**

## Features

### Core Functionality
- ✅ **Market Orders**: Execute immediate buy/sell orders at current market price
- ✅ **Limit Orders**: Set specific price levels for order execution
- ✅ **Stop-Limit Orders**: Advanced risk management with stop-loss functionality
- ✅ **OCO Orders**: One-Cancels-Other orders for sophisticated trading strategies

  
<img width="1920" height="1080" alt="Screenshot (44)" src="https://github.com/user-attachments/assets/ef918305-af7a-4cd3-8ba6-5e0ed93a1c6a" />

### Additional Features
- 🔐 **Secure credential management** via environment variables
- 📊 **Real-time account balance monitoring**
- 📋 **Open order management** with cancellation support
- 💰 **Live price checking** for any trading pair
- 📈 **Symbol information** with trading rules and precision
- 📝 **Comprehensive logging** of all API requests and responses
- 🎨 **Colorful CLI interface** with formatted output
- ✅ **Input validation** and error handling
- 🔍 **Order status tracking** and execution details

## Prerequisites

- Python 3.7 or higher
- Binance Futures Testnet account
- API credentials from Binance Testnet

## Installation

1. **Clone or download this repository**
   ```bash
   cd "C:\Users\rajgh\Desktop\trading chat bot"
   ```

2. **Install required dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   - Copy `.env.template` to `.env`
   - Fill in your Binance Testnet API credentials:
   ```bash
   copy .env.template .env
   ```
   
   Edit `.env` file:
   ```env
   BINANCE_API_KEY=your_testnet_api_key_here
   BINANCE_API_SECRET=your_testnet_api_secret_here
   ```

## Getting Binance Testnet Credentials

1. **Visit Binance Futures Testnet**
   - Go to: https://testnet.binancefuture.com/
   - Log in with your Binance account (or create one)

2. **Generate API Keys**
   - Navigate to API Management
   - Create a new API key
   - Enable "Futures" permissions
   - Copy both the API Key and Secret Key

3. **Fund Your Testnet Account**
   - Use the testnet faucet to get test USDT
   - No real money is needed or used

## Usage

### Running the Bot

**Option 1: Interactive CLI (Recommended)**
```bash
python cli.py
```

**Option 2: Direct Bot Usage**
```bash
python trading_bot.py
```

### CLI Menu Options

The interactive CLI provides the following options:

1. **Place Market Order** - Execute immediate trades
2. **Place Limit Order** - Set specific price targets
3. **Place Stop-Limit Order** - Risk management orders
4. **Place OCO Order** - Advanced trading strategies
5. **View Account Balance** - Check available funds
6. **View Open Orders** - Monitor pending orders
7. **Cancel Order** - Remove pending orders
8. **Get Current Price** - Check real-time prices
9. **View Symbol Info** - Trading rules and precision
10. **Exit** - Close the application

### Example Trading Session

```bash
# Start the bot
python cli.py

# The bot will:
# 1. Load your API credentials
# 2. Connect to Binance Futures Testnet
# 3. Display your account balance
# 4. Show the main menu

# Example: Place a limit buy order for Bitcoin
# Choose option 2 (Place Limit Order)
# Enter: BTCUSDT
# Enter: BUY
# Enter: 0.001 (quantity)
# Enter: 45000 (limit price)
# Confirm: Y
```

## Code Structure

```
trading-bot/
├── trading_bot.py      # Main bot implementation
├── cli.py             # Command-line interface
├── validators.py      # Input validation and error handling
├── requirements.txt   # Python dependencies
├── .env.template     # Environment variable template
├── .env              # Your API credentials (create this)
├── logs/             # Trading logs (auto-created)
└── README.md         # This documentation
```

### Key Classes

#### `BasicBot`
The core trading bot class with methods for:
- Order placement (market, limit, stop-limit, OCO)
- Account management
- Price checking
- Symbol validation

#### `TradingBotCLI`
Interactive command-line interface providing:
- User-friendly menus
- Input validation
- Order confirmation
- Error handling

#### `InputValidator`
Validation utilities for:
- Trading symbols
- Order quantities and prices
- Order types and sides

## Order Types Explained

### Market Orders
- Execute immediately at current market price
- Best for quick entry/exit
- No price control

### Limit Orders
- Execute only at specified price or better
- Good for precise entry points
- May not execute if price target isn't reached

### Stop-Limit Orders
- Trigger when price hits stop level
- Then place limit order at specified price
- Risk management tool

### OCO Orders (One-Cancels-Other)
- Combines limit order with stop-loss
- When one executes, the other cancels
- Advanced strategy for profit-taking and risk management

## Safety Features

### Testnet Environment
- **No real money**: All trades use test funds
- **Safe testing**: Practice strategies without financial risk
- **Real market data**: Accurate price feeds and market conditions

### Input Validation
- Symbol format checking
- Price and quantity validation
- Order type verification
- Balance checks

### Error Handling
- API error interpretation
- Network error recovery
- User-friendly error messages
- Comprehensive logging

## Logging

All bot activities are logged to:
- **Console**: Real-time feedback
- **Log files**: `logs/trading_bot_YYYYMMDD.log`

Logs include:
- API requests and responses
- Order placements and executions
- Error conditions
- Account balance changes

## Configuration

### Environment Variables
```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
DEFAULT_SYMBOL=BTCUSDT
DEFAULT_QUANTITY=0.001
```

### Trading Pairs
Common Binance Futures symbols:
- `BTCUSDT` - Bitcoin/USDT
- `ETHUSDT` - Ethereum/USDT
- `ADAUSDT` - Cardano/USDT
- `SOLUSDT` - Solana/USDT

## Troubleshooting

### Common Issues

**Connection Errors**
```
Error: Failed to initialize Binance client
```
- Check API credentials in `.env` file
- Verify testnet permissions are enabled
- Ensure internet connection is stable

**Invalid Symbol Errors**
```
Error: Symbol XXXUSDT not found
```
- Use valid Binance Futures symbols
- Check symbol spelling and format
- Verify symbol is actively traded

**Insufficient Balance**
```
Error: Insufficient balance (Code: -2010)
```
- Add test funds via Binance Testnet faucet
- Check available balance in account menu
- Reduce order quantity

**Precision Errors**
```
Error: Invalid quantity or price precision (Code: -1013)
```
- Use symbol info menu to check precision rules
- Bot automatically formats values, but manual entry may need adjustment

### Getting Help

1. **Check logs**: Review `logs/trading_bot_YYYYMMDD.log` for detailed error information
2. **Validate inputs**: Ensure all inputs meet Binance requirements
3. **Test connection**: Use account balance menu to verify API connectivity
4. **Symbol info**: Check trading rules for specific symbols

## Advanced Usage

### Programmatic Access

You can use the `BasicBot` class directly in your own scripts:

```python
from trading_bot import BasicBot, load_credentials

# Initialize bot
api_key, api_secret = load_credentials()
bot = BasicBot(api_key, api_secret, testnet=True)

# Place a market order
order = bot.place_market_order('BTCUSDT', 'BUY', 0.001)

# Check account balance
balance = bot.get_account_balance()
print(f"Available balance: {balance['availableBalance']} USDT")
```

### Custom Order Strategies

Extend the bot with your own trading strategies:

```python
class AdvancedBot(BasicBot):
    def place_dca_order(self, symbol, total_amount, num_orders):
        """Dollar Cost Averaging strategy"""
        order_size = total_amount / num_orders
        # Implementation here
        pass
    
    def place_grid_orders(self, symbol, price_range, num_levels):
        """Grid trading strategy"""
        # Implementation here
        pass
```

## API Reference

### BasicBot Methods

| Method | Description | Parameters |
|--------|-------------|------------|
| `place_market_order()` | Execute market order | symbol, side, quantity |
| `place_limit_order()` | Place limit order | symbol, side, quantity, price |
| `place_stop_limit_order()` | Place stop-limit order | symbol, side, quantity, price, stop_price |
| `place_oco_order()` | Place OCO order | symbol, side, quantity, price, stop_price, stop_limit_price |
| `get_account_balance()` | Get account info | None |
| `get_open_orders()` | List open orders | symbol (optional) |
| `cancel_order()` | Cancel order | symbol, order_id |
| `get_current_price()` | Get current price | symbol |

## Contributing

Feel free to extend this bot with additional features:

- More advanced order types (Grid, TWAP)
- WebSocket real-time data feeds
- Trading strategy backtesting
- Portfolio management features
- Risk management tools

## License

This project is for educational purposes. Use at your own risk.

## Disclaimer

- **Not financial advice**: This bot is for learning and testing only
- **No guarantees**: Past performance doesn't predict future results
- **Use responsibly**: Always understand your trading decisions
- **Testnet only**: Designed for safe testing environment

---

**Happy Testing! 🚀**

For questions or issues, review the logs and troubleshooting section above.
