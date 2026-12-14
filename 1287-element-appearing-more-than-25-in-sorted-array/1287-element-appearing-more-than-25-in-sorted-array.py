class Solution:
    def findSpecialInteger(self, arr: list[int]) -> int:
        freq={}
        n=len(arr)/4
        for i in arr:
            freq[i]=freq.get(i,0)+1
            if(freq[i]>n):
                return i