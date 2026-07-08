class Solution:
    def climbStairs(self, n: int) -> int:
        ans = [1,2]
        for i in range(2,n):
            ans.append(ans[-1]+ans[-2])
            print(ans)
        return ans[n-1]


        