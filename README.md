# Binance Futures Testnet Trading Bot

A simplified, modular Python application to place Market and Limit orders on the Binance Futures Testnet (USDT-M). Built with `python-binance`, `argparse`, and standard library logging.

## Features
- **Place Orders**: Supports MARKET and LIMIT orders for BUY/SELL sides.
- **Robust Architecture**: Separation of concerns (API layer, Business logic, Validation, CLI).
- **Error Handling & Logging**: Catches API/network errors and logs all requests and exceptions to `bot.log` while keeping the terminal UI clean.

## Setup Instructions

1. **Clone the repository / Extract the folder**
2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate