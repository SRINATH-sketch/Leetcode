class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result=[[]]
        for i in range(len(nums)):
            temp=[]
            for arr in result:
                for j in nums:
                    if(j not in arr):
                        temp.append(arr+[j])
            result=temp
        return result