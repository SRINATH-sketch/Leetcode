class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        a=0
        b=0
        for i in t:
            if b<len(s) and s[b]==i:
                b+=1
            b=max(b,a+1)
            if a<len(s) and s[a]==i:
                a+=1
        return b>=len(s)