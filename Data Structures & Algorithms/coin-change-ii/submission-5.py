class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [[0 for j in range(len(coins))] for i in range(amount)]
        if amount == 0:
            return 1
        for i in range(amount):
            for j in range(len(coins)):
                ct = 0
                if coins[j] == i+1:
                    ct += 1
                if j > 0:
                    ct += dp[i][j-1]
                if i+1-coins[j] >= 0:
                    ct += dp[i-coins[j]][j]
                dp[i][j] = ct
        # print(dp)
        return dp[amount-1][len(coins)-1]
        