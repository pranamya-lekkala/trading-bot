# Binance Futures Testnet Trading Bot

## Overview

This is a Python command-line application that places BUY and SELL MARKET and LIMIT orders on the Binance Futures Testnet (USDT-M).

## Features

- BUY and SELL orders
- MARKET and LIMIT orders
- Input validation
- Logging to a file
- Error handling
- Modular code structure

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── logging_config.py
│   ├── orders.py
│   └── validators.py
│
├── logs/
│   └── trading.log
│
├── cli.py
├── requirements.txt
├── README.md
└── .env
```

## Installation

1. Install Python 3.
2. Install the required packages:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file:

```
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_SECRET_KEY
```

## Running the Program

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

## Assumptions

- Uses Binance Futures Testnet.
- API keys are stored in a `.env` file.
- Logs are saved in `logs/trading.log`.