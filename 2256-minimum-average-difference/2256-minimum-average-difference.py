class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        from typing import List
        n=len(nums)
        ans=0
        min_diff=float('inf') 
        prefix_sum=0
        suffix_sum=sum(nums)
        for i,num in enumerate(nums):
            prefix_sum+=num
            suffix_sum-=num
            prefix_avg=prefix_sum//(i+1)            
            suffix_avg=0 if i==n-1 else suffix_sum//(n-1-i)
            diff=abs(prefix_avg-suffix_avg)
            
            if diff<min_diff:
                min_diff=diff
                ans=i
        return ans