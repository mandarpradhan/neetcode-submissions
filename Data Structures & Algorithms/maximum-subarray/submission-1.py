class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        runningSum = nums[0]
        ans = nums[0]
        minCumul = min(nums[0], 0)

        for i in range(1, len(nums)):
            runningSum += nums[i]
            ans = max(ans, runningSum-minCumul)
            minCumul = min(minCumul, runningSum)
            print(minCumul, ans, runningSum)

        return ans
        