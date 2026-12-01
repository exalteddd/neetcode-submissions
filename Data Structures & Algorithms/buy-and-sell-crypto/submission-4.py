class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy,sell = prices[0],prices[0]
        maxi = 0
        for price in prices:
            if price < buy:
                buy,sell = price,price
            if price > sell:
                sell = price
                maxi = max(maxi,sell-buy)
        return maxi
            
        