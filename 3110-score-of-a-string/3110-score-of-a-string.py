class Solution:
    def scoreOfString(self, s: str) -> int:
        res=0
        for i  in range(1,len(s)):
            adj=abs(ord(s[i-1])-ord(s[i]))
            res+=adj
        return res


        