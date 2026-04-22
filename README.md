# Binance Futures Testnet Trading Bot

A professional CLI-based Python application for placing **MARKET**, **LIMIT**, and **STOP-LIMIT** orders on the [Binance USDT-M Futures Testnet](https://testnet.binancefuture.com).

---

## Features

- **MARKET orders** — instant execution at current market price
- **LIMIT orders** — execute at a specified price (GTC)
- **STOP-LIMIT orders** — trigger a limit order when a stop price is reached
- **Input validation** — auto-uppercase, clear error hints
- **Structured logging** — console + `logs/trading.log`
- **Clean output** — formatted order summaries and responses
- **Secure config** — API keys loaded from `.env` via `python-dotenv`

---

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py          # Package init
│   ├── client.py            # Binance client wrapper
│   ├── orders.py            # Order placement logic
│   ├── validators.py        # Input validation
│   └── logging_config.py    # Logging setup
├── logs/                    # Auto-created log directory
│   └── trading.log          # Application logs
├── cli.py                   # CLI entry point
├── .env                     # API keys (git-ignored)
├── .env.example             # Template for .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Clone the repository

```bash
git clone <repo-url>
cd trading_bot
```

### 2. Create a virtual environment (optional but recommended)

```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

Copy the example env file and add your [Binance Futures Testnet](https://testnet.binancefuture.com) API credentials:

```bash
cp .env.example .env
```

Edit `.env`:

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
```

> **Note:** Never commit your `.env` file. It is already listed in `.gitignore`.

---

## Usage

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 100000
```

### STOP-LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_LIMIT --quantity 0.001 --price 99000 --stop-price 99500
```

### Help

```bash
python cli.py --help
```

---

## Sample Output

### MARKET Order

```
──────────────────────────────────────────────────
  ORDER REQUEST SUMMARY
──────────────────────────────────────────────────
  Symbol        : BTCUSDT
  Side          : BUY
  Order Type    : MARKET
  Quantity      : 0.001
──────────────────────────────────────────────────

══════════════════════════════════════════════════
  ORDER EXECUTED SUCCESSFULLY
══════════════════════════════════════════════════
  Order ID      : 123456789
  Symbol        : BTCUSDT
  Side          : BUY
  Type          : MARKET
  Status        : FILLED
  Quantity      : 0.001
  Executed Qty  : 0.001
  Price         : 0
  Avg Price     : 94250.50
  Time In Force : GTC
══════════════════════════════════════════════════

✅  Order placed successfully!
```

### Validation Error

```
❌  Validation Error: Price is required for LIMIT orders. Use --price <value>.
```

---

## Sample Log Output

```
2026-04-22 13:20:00 | INFO     | trading_bot | Binance Futures Testnet client initialised successfully.
2026-04-22 13:20:00 | INFO     | trading_bot | Placing MARKET BUY order: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'MARKET', 'quantity': 0.001}
2026-04-22 13:20:01 | INFO     | trading_bot | Order response: {'orderId': 123456789, 'status': 'FILLED', ...}
```

---

## Assumptions

- This application targets the **Binance Futures Testnet** only — no real funds are used.
- The `python-binance` library handles request signing and HTTP communication.
- STOP-LIMIT orders use `type=STOP` in the Binance API with both `price` and `stopPrice`.
- All LIMIT/STOP-LIMIT orders default to **GTC** (Good-Til-Cancelled) time-in-force.
- The user has already created API keys on the [Binance Futures Testnet](https://testnet.binancefuture.com).

---

## Dependencies

| Package          | Purpose                        |
|------------------|--------------------------------|
| `python-binance` | Binance API client library     |
| `python-dotenv`  | Load `.env` environment vars   |

---

## License

This project is for educational / assessment purposes.
