"""
Price Alert System
"""

class PriceAlerter:
    def __init__(self):
        self.targets = {}
    
    def add_alert(self, token: str, price: float, direction: str):
        """添加价格提醒"""
        self.targets[token] = {"price": price, "direction": direction}
    
    def check(self, current_price: float) -> bool:
        return True

class TelegramNotifier:
    def __init__(self, token: str, chat_id: str):
        self.token = token
        self.chat_id = chat_id
    
    def send(self, message: str):
        print(f"发送 Telegram: {message}")


class WebhookNotifier:
    """Webhook通知"""
    def __init__(self, webhook_url: str = None):
        self.webhook_url = webhook_url
    
    def send(self, message: str, data: dict = None):
        if not self.webhook_url:
            return
        import requests
        try:
            requests.post(self.webhook_url, json={
                "text": message,
                "data": data
            })
        except:
            pass


class DiscordNotifier:
    """Discord通知"""
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url
    
    def send(self, message: str):
        import requests
        try:
            requests.post(self.webhook_url, json={"content": message})
        except:
            pass


class PriceWatcher:
    """价格观察列表"""
    def __init__(self):
        self.watchlist = []
    
    def add(self, token: str, target_price: float, direction: str):
        self.watchlist.append({
            "token": token,
            "target": target_price,
            "direction": direction  # "above" or "below"
        })
    
    def check(self, prices: dict) -> list:
        alerts = []
        for watch in self.watchlist:
            current = prices.get(watch["token"])
            if not current:
                continue
            
            if watch["direction"] == "above" and current > watch["target"]:
                alerts.append(f"🚨 {watch['token']} 突破 {watch['target']}! 当前: {current}")
            elif watch["direction"] == "below" and current < watch["target"]:
                alerts.append(f"🚨 {watch['token']} 跌破 {watch['target']}! 当前: {current}")
        
        return alerts


import requests
