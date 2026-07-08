class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        dp = [[0 for i in range(len(prices))] for j in range(2)]
        dp[0][0] = -prices[0]
        for j in range(1, len(prices)):
            dp[0][j] = max(dp[0][j-1], dp[1][j-2]-prices[j])
            dp[1][j] = max(dp[1][j-1], prices[j]+dp[0][j-1])
        print(dp)
        return dp[1][len(prices)-1]
        