class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        dp = [[0 for i in range(len(text1))] for j in range(len(text2))]
        dp[0][0] = 1 if text1[0] == text2[0] else 0
        for i in range(len(text2)):
            for j in range(len(text1)):
                if text2[i] == text1[j]:
                    dp[i][j] = 1 + dp[i-1][j-1] if i > 0 and j > 0 else 1
                else:
                    l = dp[i-1][j] if i > 0 else 0
                    t = dp[i][j-1] if j > 0 else 0
                    dp[i][j] += max(l, t)
        # print(dp)
        return dp[len(text2)-1][len(text1)-1]
        