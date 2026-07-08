import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        nums = [-num for num in nums]
        heapq.heapify(nums)
        self.heap = nums
        self.k = k

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, -val)
        temp = []
        for i in range(self.k):
            temp.append(heapq.heappop(self.heap))
        ans = -temp[-1]
        for i in range(self.k):
            heapq.heappush(self.heap, temp[i])
        return ans
        
        
