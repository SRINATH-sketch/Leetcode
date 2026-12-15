class Solution:
    def numberOfSubarrays(self, nums: list[int], k: int) -> int:
        def count(k):
            result=0
            left=0
            c=0
    
            for j in range(len(nums)):
                if(nums[j]%2!=0):
                    c+=1
                
                while(c>k):
                    if(nums[left]%2!=0):
                        c-=1
                    left+=1
                result+=j-left+1
            return result
        return count(k)-count(k-1)