class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = set()
        nums = sorted(nums)
        for i in range(len(nums)-2):
            target = nums[i]
            subarr = nums[i+1:]
            l = 0
            r = len(subarr) - 1
            
            # print(target)
            while l < r:
                if subarr[l] + subarr[r] + target == 0:
                    ans.add((target, subarr[l], subarr[r]))
                if subarr[l] + subarr[r] + target > 0:
                    r -= 1
                else:
                    l += 1
        return [list(ele) for ele in ans]

        