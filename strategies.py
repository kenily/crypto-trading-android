
"""
Trading Strategies Module
"""

import time
import random
from typing import Dict, List

class Strategy:
    """Base strategy class"""
    def __init__(self, config: Dict):
        self.config = config
    
    def analyze(self, data: List[Dict]) -> str:
        raise NotImplementedError
    
    def execute(self):
        raise NotImplementedError


class GridStrategy(Strategy):
    """Grid trading strategy"""
    def __init__(self, config: Dict):
        super().__init__(config)
        self.grid_levels = config.get("grid_levels", 10)
        self.price_range = config.get("price_range", 0.05)
        self.orders = []
    
    def analyze(self, data: List[Dict]) -> str:
        current_price = data[-1]["price"]
        lower = current_price * (1 - self.price_range)
        upper = current_price * (1 + self.price_range)
        
        # Generate grid levels
        grid_prices = []
        step = (upper - lower) / self.grid_levels
        for i in range(self.grid_levels + 1):
            grid_prices.append(lower + i * step)
        
        return "grid_levels_generated"
    
    def execute(self):
        """Execute grid trading"""
        print("Executing grid strategy...")


class MACDStrategy(Strategy):
    """MACD indicator strategy"""
    def __init__(self, config: Dict):
        super().__init__(config)
        self.fast_period = config.get("fast_period", 12)
        self.slow_period = config.get("slow_period", 26)
        self.signal_period = config.get("signal_period", 9)
    
    def calculate_ema(self, prices: List[float], period: int) -> float:
        """Calculate EMA"""
        if len(prices) < period:
            return sum(prices) / len(prices) if prices else 0
        
        multiplier = 2 / (period + 1)
        ema = sum(prices[:period]) / period
        
        for price in prices[period:]:
            ema = (price - ema) * multiplier + ema
        
        return ema
    
    def analyze(self, data: List[Dict]) -> str:
        prices = [d["price"] for d in data]
        
        ema_fast = self.calculate_ema(prices, self.fast_period)
        ema_slow = self.calculate_ema(prices, self.slow_period)
        
        macd = ema_fast - ema_slow
        
        if macd > 0:
            return "buy"
        elif macd < 0:
            return "sell"
        return "hold"


class RSIStrategy(Strategy):
    """RSI indicator strategy"""
    def __init__(self, config: Dict):
        super().__init__(config)
        self.period = config.get("rsi_period", 14)
        self.overbought = config.get("overbought", 70)
        self.oversold = config.get("oversold", 30)
    
    def calculate_rsi(self, prices: List[float]) -> float:
        """Calculate RSI"""
        if len(prices) < self.period + 1:
            return 50
        
        gains = []
        losses = []
        
        for i in range(1, len(prices)):
            change = prices[i] - prices[i-1]
            if change > 0:
                gains.append(change)
                losses.append(0)
            else:
                gains.append(0)
                losses.append(abs(change))
        
        avg_gain = sum(gains[-self.period:]) / self.period
        avg_loss = sum(losses[-self.period:]) / self.period
        
        if avg_loss == 0:
            return 100
        
        rs = avg_gain / avg_loss
        rsi = 100 - (100 / (1 + rs))
        
        return rsi
    
    def analyze(self, data: List[Dict]) -> str:
        prices = [d["price"] for d in data]
        rsi = self.calculate_rsi(prices)
        
        if rsi < self.oversold:
            return "buy"
        elif rsi > self.overbought:
            return "sell"
        return "hold"


class ArbitrageStrategy(Strategy):
    """Cross-exchange arbitrage strategy"""
    def __init__(self, config: Dict):
        super().__init__(config)
        self.min_profit_percent = config.get("min_profit", 0.5)
    
    def find_arbitrage(self, prices: Dict[str, Dict[str, float]]) -> Dict:
        """Find arbitrage opportunities"""
        opportunities = []
        
        exchanges = list(prices.keys())
        for i in range(len(exchanges)):
            for j in range(i + 1, len(exchanges)):
                ex1, ex2 = exchanges[i], exchanges[j]
                
                if ex1 in prices and ex2 in prices:
                    price1 = prices[ex1].get("bid", 0)
                    price2 = prices[ex2].get("ask", 0)
                    
                    if price1 > 0 and price2 > 0:
                        profit = (price1 - price2) / price2 * 100
                        
                        if profit > self.min_profit_percent:
                            opportunities.append({
                                "buy_exchange": ex2,
                                "sell_exchange": ex1,
                                "buy_price": price2,
                                "sell_price": price1,
                                "profit_percent": profit
                            })
        
        return opportunities
    
    def analyze(self, data: List[Dict]) -> str:
        # Simplified - would fetch from multiple exchanges
        return "hold"


class DollarCostAverage(Strategy):
    """DCA strategy"""
    def __init__(self, config: Dict):
        super().__init__(config)
        self.investment_amount = config.get("amount", 100)
        self.interval_hours = config.get("interval", 24)
    
    def analyze(self, data: List[Dict]) -> str:
        return "buy"
    
    def execute(self):
        """Execute DCA purchase"""
        print(f"Executing DCA: ${self.investment_amount}")


# Strategy Factory
class StrategyFactory:
    @staticmethod
    def create(strategy_name: str, config: Dict) -> Strategy:
        strategies = {
            "grid": GridStrategy,
            "macd": MACDStrategy,
            "rsi": RSIStrategy,
            "arbitrage": ArbitrageStrategy,
            "dca": DollarCostAverage
        }
        
        strategy_class = strategies.get(strategy_name.lower())
        if not strategy_class:
            raise ValueError(f"Unknown strategy: {strategy_name}")
        
        return strategy_class(config)
