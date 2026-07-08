class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        minLeft = prices[0]

        for i in range(len(prices)):
            ans = max(ans, prices[i]-minLeft)
            minLeft = min(minLeft, prices[i])

        return ans
        