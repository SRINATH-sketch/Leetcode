class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n=len(nums)
        left=[2]*n
        right=[2]*n
        left[0]=right[-1]=1

        for i in range(2,n):
            if nums[i]-nums[i-1]==nums[i-1]-nums[i-2]:
                left[i]=left[i-1]+1

        for i in range(n-3,-1,-1):
            if nums[i+1]-nums[i]==nums[i+2]-nums[i+1]:
                right[i]=right[i+1]+1

        ans=max(left[n-2],right[1])+1

        for i in range(1,n-1):
            diff=nums[i+1]-nums[i-1]

            ans=max(ans,left[i-1]+1,right[i+1]+1)

            if diff%2==0:
                d=diff//2

                l=left[i-1] if i>1 and nums[i-1]-nums[i-2]==d else 1
                r=right[i+1] if i<n-2 and nums[i+2]-nums[i+1]==d else 1

                ans=max(ans,l+r+1)

        return ans