class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result=[[]]
        for i in range(len(nums)):
            temp=[]
            for i in result:
                for j in nums:
                    if(j not in i):
                        temp.append(i+[j])
            result=temp
        return result