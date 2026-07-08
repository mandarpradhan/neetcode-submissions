from collections import defaultdict
class Solution:
    def generate_cts(self, s: str) -> Dict[str]:
        cts = defaultdict(int)
        for i in range(len(s)):
            cts[s[i]] += 1
        return cts


    def isAnagram(self, s: str, t: str) -> bool:
        
        s_cts = self.generate_cts(s)
        t_cts = self.generate_cts(t)

        print(s_cts, t_cts)

        if len(s_cts) != len(t_cts):
            return False
        for ch in s_cts:
            if ch not in t_cts or s_cts[ch] != t_cts[ch]:
                return False
        return True

        

        