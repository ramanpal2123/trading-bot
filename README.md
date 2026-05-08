# Trading Bot - Binance Futures Testnet

Python trading bot for Binance Futures Testnet

## Setup

pip install -r requirements.txt

## How to Run

### Market Order
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

### Limit Order
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 45000

## Scalability Note
- Redis caching for rate limiting
- Docker containerization ready
- Microservices architecture possible