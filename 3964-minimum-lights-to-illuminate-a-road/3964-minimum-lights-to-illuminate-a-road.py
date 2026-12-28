class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        diff=[0]*(n + 1)
        for i,v in enumerate(lights):
            if v>0:
                l=max(0,i-v)
                r=min(n-1,i+v)
                diff[l]+=1
                diff[r+1]-=1
        ans=0
        curr=0
        for i in range(n):
            curr+=diff[i]
            if curr==0:
                ans+=1
                curr+=1
                diff[min(i+3,n)]-=1
        return ans