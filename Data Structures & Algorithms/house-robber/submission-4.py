class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        ans = [0, nums[0]]

        for i in range(1, len(nums)):
            ans.append(max(ans[-1], ans[-2]+nums[i]))
            # print(ans)

        return max(ans[-1], ans[-2])
        