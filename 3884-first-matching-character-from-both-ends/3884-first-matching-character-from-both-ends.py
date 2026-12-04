class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        i=0
        c=0
        index=float('inf')
        while(i<n):
            if(s[i]==s[n-i-1]):
                index=min(index,i)
            i+=1
        if(index!=float('inf')):
            return index
        return -1