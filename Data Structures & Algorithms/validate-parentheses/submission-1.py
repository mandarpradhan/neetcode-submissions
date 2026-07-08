class Solution:
    def isValid(self, s: str) -> bool:
        st = []
        opened = ['[', '{', '(']
        pairs = {']':'[', '}':'{', ')':'('}

        for i in range(len(s)):
            if s[i] in opened:
                st.append(s[i])
            else:
                if not st or pairs[s[i]] != st.pop(-1):
                    return False
        
        return not st
        