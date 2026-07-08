import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        cts = defaultdict(int)
        for i in range(len(nums)):
            cts[nums[i]] += 1
        final_heap = []
        for num in cts:
            heapq.heappush(final_heap, (-cts[num],num))
        # print(final_heap)
        ans = []
        for i in range(k):
            ans.append(heapq.heappop(final_heap)[1])
        return ans

        