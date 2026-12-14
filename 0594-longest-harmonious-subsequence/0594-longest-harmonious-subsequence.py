class Solution:
    def findLHS(self, nums: list[int]) -> int:
        freq={}
        for i in nums:
            freq[i]=freq.get(i,0)+1
        result=0
        for i in freq:
            if(i+1 in freq):
                result=max(result,freq[i]+freq[i+1])
        return result