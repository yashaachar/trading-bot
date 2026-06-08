# 🤖 Binance Futures Testnet Trading Bot

A lightweight Python CLI application to place **Market** and **Limit** orders on the **Binance Futures Testnet (USDT-M)**. Built with clean layered architecture, structured logging, and robust error handling.

---

## 📁 Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance API client (auth + HTTP)
│   ├── orders.py          # Order placement logic + output formatting
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Structured file + console logging
├── logs/                  # Auto-created log files
├── cli.py                 # CLI entry point (argparse)
├── .env                   # API credentials (not committed)
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/trading-bot.git
cd trading-bot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get Testnet API Keys
- Go to [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
- Register/login and navigate to **API Management**
- Generate a new API Key and Secret Key

### 4. Create a `.env` file
```bash
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

---

## 🚀 How to Run

### Market BUY order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Limit SELL order
```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3000
```

### Market SELL order
```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

## 📤 Sample Output

```
==================================================
📋 ORDER REQUEST SUMMARY
==================================================
  Symbol     : BTCUSDT
  Side       : BUY
  Order Type : MARKET
  Quantity   : 0.001
==================================================

✅ ORDER PLACED SUCCESSFULLY
--------------------------------------------------
  Order ID     : 3279152418
  Status       : FILLED
  Symbol       : BTCUSDT
  Side         : BUY
  Type         : MARKET
  Executed Qty : 0.001
  Avg Price    : 67432.50
--------------------------------------------------
```

---

## 📝 Logging

Logs are saved to `logs/trading_bot_YYYYMMDD.log` automatically.

Each log entry includes:
- Timestamp
- Log level (DEBUG / INFO / ERROR)
- Module name
- Request params and full API response
- Error details if any

---

## 🔒 Assumptions

- All orders are placed on **Binance Futures Testnet** — no real funds involved.
- The bot supports `BTCUSDT`, `ETHUSDT`, and any valid USDT-M futures pair.
- For LIMIT orders, `timeInForce` is set to `GTC` (Good Till Cancelled) by default.
- API keys must be testnet keys — real Binance keys will not work here.
