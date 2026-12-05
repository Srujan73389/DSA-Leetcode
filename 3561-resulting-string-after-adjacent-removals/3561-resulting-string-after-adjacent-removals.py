class Solution:
    def resultingString(self, s: str) -> str:
        res=[]
        for ch in s:
            if res:
                prev=res[-1]
                diff=abs(ord(prev)-ord(ch))
                if diff==1 or diff==25:
                    res.pop()
                    continue
            res.append(ch)
        return ''.join(res)
        