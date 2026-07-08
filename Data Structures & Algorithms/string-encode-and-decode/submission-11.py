class Solution:

    def encode(self, strs: List[str]) -> str:
        ans = ""
        for st in strs:
            ln = len(st)
            ans += str(ln)+"#"+st
        # print(ans)
        return ans

    def decode(self, s: str) -> List[str]:
        ans = []
        i = 0
        while i < len(s):
            # print(ans,s[i])
            ln = 0
            while i < len(s) and s[i].isdigit():
                ln *= 10
                ln += int(s[i])
                i+=1
            # print(ln)
            i+=1
            wrd = ""
            for j in range(ln):
                wrd += s[i]
                i+=1
                # print(wrd)
            ans.append(wrd)
        return ans
        
