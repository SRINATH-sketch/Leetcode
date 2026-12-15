class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        def solve(k):
            if(k<0):
                return 0
            left=0
            sub=0
            res=0
            for j in range(len(nums)):
                sub+=nums[j]
                while(sub>k):
                    sub-=nums[left]
                    left+=1
                res+=j-left+1
            return res

        return solve(goal)-solve(goal-1)