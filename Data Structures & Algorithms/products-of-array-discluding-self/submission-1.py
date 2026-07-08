class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        r, l = [1], [1]
        for i in range(1,len(nums)):
            l = l + [l[-1]*nums[i-1]]
            r = [r[0] * nums[len(nums)-i] ] + r
        # print(l,r,nums)
        ans = [l[i]*r[i] for i in range(len(nums))]

        return ans 

        