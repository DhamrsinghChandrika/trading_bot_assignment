# Binance Trading Bot (Testnet)

## 📌 Setup

1. Clone repo / download project
2. Install dependencies:
   pip install -r requirements.txt

3. Add your API keys in .env file

## ▶️ Run

### Market Order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### Limit Order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 30000

## ✅ Features
- Market & Limit Orders
- CLI Input
- Logging
- Error Handling

## 📁 Logs
Check `trading_bot.log` file

“The bot uses a modular structure with a mock API layer to simulate Binance Futures Testnet responses. The system is designed to be easily extendable to real API integration.”