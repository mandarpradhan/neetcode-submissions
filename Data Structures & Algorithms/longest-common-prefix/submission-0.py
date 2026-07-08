class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 1:
            return strs[0]
        last_prefix = strs[0]
        for i in range(1, len(strs)):
            pt = 0
            cur_prefix = ""
            while pt < len(last_prefix) and pt < len(strs[i]):
                if last_prefix[pt] == strs[i][pt]:
                    cur_prefix += last_prefix[pt]
                else:
                    break
                pt += 1
            last_prefix = cur_prefix

        
        return last_prefix



            
        