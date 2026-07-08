import heapq
def dist(point):
    return point[0]**2 + point[1]**2
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for point in points:
            heapq.heappush(heap, (dist(point), point[0], point[1]))
        ans = []
        for i in range(k):
            _,x,y = heapq.heappop(heap)
            ans.append([x, y])
        return ans
        