class MarketplaceBidValidator:
    def __init__(self, max_provider_limit):
        """初始化市場競價系統，設定提供者最高接納限制"""
        self.max_provider_limit = max_provider_limit
        self.active_bids = {}

    def place_bid(self, taker_id, bid_amount):
        """處理接單者出價，驗證是否超過提供者限制"""
        if bid_amount > self.max_provider_limit:
            return False, f"出價失敗：金額 {bid_amount} 超過提供者限制 ({self.max_provider_limit})。"
        
        self.active_bids[taker_id] = bid_amount
        return True, f"出價成功：接單者 {taker_id} 成功出價 {bid_amount}。"

    def cancel_bid(self, taker_id):
        """處理接單者取消權限"""
        if taker_id in self.active_bids:
            del self.active_bids[taker_id]
            return True, f"取消成功：已移除接單者 {taker_id} 的出價。"
        return False, "取消失敗：找不到該接單者的出價紀錄。"

# 測試代碼
if __name__ == "__main__":
    validator = MarketplaceBidValidator(max_provider_limit=5000)
    print(validator.place_bid("Taker_A", 4500)[1])
    print(validator.place_bid("Taker_B", 6000)[1])
    print(validator.cancel_bid("Taker_A")[1])