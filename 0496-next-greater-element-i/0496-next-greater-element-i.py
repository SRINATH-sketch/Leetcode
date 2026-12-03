class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        arr=[]
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                if(nums1[i]==nums2[j]):
                    found=False
                    for k in nums2[j+1::]:
                        if(k>nums2[j]):
                            arr.append(k)
                            found=True
                            break
                    if(found==False):
                        arr.append(-1)
            
        return arr    