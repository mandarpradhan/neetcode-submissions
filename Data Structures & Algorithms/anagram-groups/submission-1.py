class Solution:
    def get_sgn(self, s:str)->str:
        cts = [0 for i in range(26)]
        for i in range(len(s)):
            cts[ord(s[i])-ord('a')] +=1
        sgn = ""
        for i in range(26):
            sgn+=("#" + str(cts[i]))
        return sgn

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list[str])
        for st in strs:
            sgn = self.get_sgn(st)
            # print(sgn)
            groups[sgn].append(st)
        # print(groups)
        return [groups[group] for group in groups]
        