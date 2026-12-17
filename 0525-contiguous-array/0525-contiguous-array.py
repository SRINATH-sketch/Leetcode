class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        max_len=0
        prefix=0
        seen={0:-1}
        for i in range(len(nums)):
            if(nums[i]==0):
                prefix-=1
            else:
                prefix+=1
            if(prefix in seen):
                length=i-seen[prefix]
                max_len=max(max_len,length)
            else:
                seen[prefix]=i
        return max_len


        # if(nums.count(1)==len(nums) or nums.count(0)==len(nums)):
        #     return 0
        # result=[]
        # for i in range(len(nums)):
        #     zero=0
        #     one=0
        #     for j in range(i,len(nums)):
        #         if(nums[j]==0):
        #             zero+=1
        #         elif(nums[j]==1):
        #             one+=1
        #         if(zero==one):
        #             result.append(j-i+1)

        # return max(result)