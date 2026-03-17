"""
Configuration for Crypto Automation Bot
"""

# Exchange API Keys
EXCHANGE_CONFIG = {
    "binance": {
        "api_key": "",
        "api_secret": "",
        "testnet": True
    },
    "coinbase": {
        "api_key": "",
        "api_secret": ""
    }
}

# Trading Settings
TRADING_CONFIG = {
    "default_pair": "BTC/USDT",
    "max_position": 0.1,
    "stop_loss_percent": 2.0,
    "take_profit_percent": 5.0
}

# Alert Settings
ALERT_CONFIG = {
    "telegram_bot_token": "",
    "telegram_chat_id": "",
    "price_alerts": []
}

# Portfolio Settings
PORTFOLIO_CONFIG = {
    "wallets": [],
    "rebalance_threshold": 0.1
}
