class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        ans = [cost[0], cost[1]]

        for i in range(2,len(cost)):
            ans.append(min(cost[i]+ans[i-2], cost[i]+ans[i-1]))
            print(ans)

        return min(ans[len(cost)-1], ans[len(cost)-2])

        