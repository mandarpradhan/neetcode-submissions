class Solution:
    def hammingWeight(self, n: int) -> int:
        ans = 0
        while n > 0:
            print(n, n%2, ans)
            ans += n % 2
            n = n >> 1

            
        
        return ans