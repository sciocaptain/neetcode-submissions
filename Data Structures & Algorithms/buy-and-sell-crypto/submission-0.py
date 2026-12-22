class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        maxi = 0

        for r in range(0, len(prices)):
            maxi = max(prices[r] - prices[l], maxi)
            if prices[r] < prices[l]:
                l = r
        return maxi
            