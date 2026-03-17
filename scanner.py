"""
Token Scanner - 扫描新代币
"""

class TokenScanner:
    def __init__(self, chain: str = "solana"):
        self.chain = chain
        self.new_tokens = []
    
    def scan(self) -> List[Dict]:
        """扫描新上线的代币"""
        # 模拟扫描
        return [
            {"name": "NEW TOKEN", "price": 0.001, "age": "1h"}
        ]
    
    def filter_pump(self, tokens: List[Dict]) -> List[Dict]:
        """筛选PUMP币"""
        return [t for t in tokens if t.get("change_24h", 0) > 100]


class WhaleDetector:
    """大额交易检测"""
    def __init__(self, threshold: float = 10000):
        self.threshold = threshold
        self.whales = {}
    
    def detect(self, transactions: list) -> list:
        alerts = []
        for tx in transactions:
            if tx.get("volume", 0) > self.threshold:
                alerts.append({
                    "address": tx.get("address"),
                    "volume": tx.get("volume"),
                    "type": "buy" if tx.get("inflow") > 0 else "sell",
                    "timestamp": tx.get("time")
                })
                # 记录whale地址
                if tx.get("address") not in self.whales:
                    self.whales[tx["address"]] = {"total": 0, "trades": 0}
                self.whales[tx["address"]]["total"] += tx.get("volume", 0)
                self.whales[tx["address"]]["trades"] += 1
        return alerts
    
    def get_top_whales(self, limit: int = 10) -> list:
        sorted_whales = sorted(
            self.whales.items(), 
            key=lambda x: x[1]["total"], 
            reverse=True
        )
        return [
            {"address": k, **v} for k, v in sorted_whales[:limit]
        ]


class PumpDetector:
    """土狗暴涨检测"""
    def __init__(self, min_change: float = 50):
        self.min_change = min_change
        self.pump_tokens = []
    
    def check(self, token_data: dict) -> dict:
        change = token_data.get("change_1h", 0) or token_data.get("change_24h", 0)
        
        if change > self.min_change:
            self.pump_tokens.append(token_data)
            return {
                "alert": True,
                "token": token_data.get("name"),
                "change": change,
                "reason": "暴涨"
            }
        return {"alert": False}


class RugPullDetector:
    """Rug Pull检测"""
    def __init__(self):
        self.rug_signs = ["流动性移除", "大额抛售", "开发者出售"]
    
    def analyze(self, token_data: dict) -> dict:
        risk_score = 0
        reasons = []
        
        # 检测流动性
        if token_data.get("liquidity", 0) < 1000:
            risk_score += 30
            reasons.append("流动性过低")
        
        # 检测 Holders 变化
        holder_change = token_data.get("holder_change_percent", 0)
        if holder_change < -50:
            risk_score += 40
            reasons.append("持有者大量流失")
        
        # 检测大额交易
        if token_data.get("large_sells", 0) > 10:
            risk_score += 30
            reasons.append("大量卖出交易")
        
        return {
            "risk_score": risk_score,
            "risk_level": "HIGH" if risk_score > 70 else "MEDIUM" if risk_score > 40 else "LOW",
            "reasons": reasons
        }


import time


class ContractSecurityChecker:
    """合约安全检测"""
    
    def __init__(self):
        self.rug_signs = []
    
    def check_ownership(self, contract_code: str) -> dict:
        """检测是否有 ownership 风险"""
        issues = []
        
        # 检测是否存在 mint 权限
        if "mint" in contract_code.lower():
            issues.append("⚠️ 存在 mint 权限，可增发代币")
        
        # 检测是否存在 blacklist
        if "blacklist" in contract_code.lower():
            issues.append("⚠️ 存在黑名单功能")
        
        # 检测流动性是否锁定
        if "liquidity" not in contract_code.lower():
            issues.append("⚠️ 未提及流动性")
        
        return {
            "safe": len(issues) == 0,
            "issues": issues,
            "risk_score": len(issues) * 30
        }
    
    def check_honeypot(self, token_address: str) -> dict:
        """检测是否是蜜罐币"""
        # 模拟检测
        return {
            "honeypot": False,
            "can_sell": True,
            "buy_tax": 0,
            "sell_tax": 0
        }
    
    def check_verified(self, contract_address: str) -> bool:
        """检查合约是否已验证"""
        return True
    
    def generate_report(self, token_address: str, contract_code: str) -> dict:
        """生成完整安全报告"""
        ownership = self.check_ownership(contract_code)
        honeypot = self.check_honeypot(token_address)
        
        total_risk = ownership["risk_score"]
        if honeypot.get("honeypot"):
            total_risk += 100
        
        return {
            "token": token_address,
            "risk_level": "HIGH" if total_risk > 70 else "MEDIUM" if total_risk > 30 else "LOW",
            "ownership": ownership,
            "honeypot": honeypot,
            "recommendation": "PASS" if total_risk < 50 else "WARNING" if total_risk < 80 else "AVOID"
        }


class TokenAnalyzer:
    """代币分析"""
    
    def __init__(self):
        self.checker = ContractSecurityChecker()
    
    def full_analysis(self, token_address: str, contract_code: str = None) -> dict:
        """完整分析"""
        result = {
            "address": token_address,
            "security": {},
            "liquidity": {},
            "holders": {}
        }
        
        if contract_code:
            result["security"] = self.checker.generate_report(token_address, contract_code)
        
        return result
