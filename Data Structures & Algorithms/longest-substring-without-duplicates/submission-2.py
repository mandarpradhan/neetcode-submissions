class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0

        seen = dict()
        ans = 0
        l = 0

        for i in range(len(s)):
            if s[i] in seen and seen[s[i]] >= l:
                l = seen[s[i]] + 1
            ans = max(ans, i-l+1)
            seen[s[i]] = i

            # print(ans, i-l+1, l, i)
        
        return ans
        