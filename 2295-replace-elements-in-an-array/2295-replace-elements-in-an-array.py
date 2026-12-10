class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos={}
        for i in range(len(nums)):
            pos[nums[i]]=i
        for a, b in operations:
            idx=pos[a]
            nums[idx]=b
            del pos[a]
            pos[b]=idx
        return nums