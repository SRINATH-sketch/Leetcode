class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result=[]
        arr=[]
        def backtrack(start):
            result.append(arr.copy())
            
            for j in range(start,len(nums)):
                arr.append(nums[j])
                backtrack(j+1)
                arr.pop()

        backtrack(0)
        return result