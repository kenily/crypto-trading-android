"""
Alert Management Module
"""

import requests
import time
from typing import List, Dict

class AlertManager:
    def __init__(self, config_path: str = "config.py"):
        self.config = {}
        self.alerts = []
        self.telegram_token = ""
        self.telegram_chat_id = ""
        
    def add_alert(self, symbol: str, price: float, direction: str):
        """Add price alert"""
        self.alerts.append({
            "symbol": symbol,
            "price": price,
            "direction": direction  # "above" or "below"
        })
    
    def send_telegram(self, message: str):
        """Send Telegram message"""
        if not self.telegram_token:
            return
        url = f"https://api.telegram.org/bot{self.telegram_token}/sendMessage"
        data = {"chat_id": self.telegram_chat_id, "text": message}
        requests.post(url, data=data)
    
    def check_alerts(self, prices: Dict[str, float]):
        """Check if any alerts triggered"""
        for alert in self.alerts:
            symbol = alert["symbol"]
            if symbol not in prices:
                continue
                
            current_price = prices[symbol]
            target_price = alert["price"]
            
            if alert["direction"] == "above" and current_price >= target_price:
                self.send_telegram(f"🚀 {symbol} above {target_price}! Current: {current_price}")
            elif alert["direction"] == "below" and current_price <= target_price:
                self.send_telegram(f"📉 {symbol} below {target_price}! Current: {current_price}")
    
    def run(self):
        """Main alert loop"""
        while True:
            try:
                # Check prices and alerts
                time.sleep(60)
            except Exception as e:
                print(f"Error: {e}")
                time.sleep(60)
