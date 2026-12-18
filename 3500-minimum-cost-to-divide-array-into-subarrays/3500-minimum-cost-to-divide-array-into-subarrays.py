class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        t=sum(cost)
        h=[(0, 0)]
        x=c=j=res=0
        for a, b in zip(nums,cost):
            x+=a
            c+=b

            while j+1<len(h) and h[j+1][0] * x + h[j+1][1]<=h[j][0] * x+h[j][1]:
                j+=1
            res=x*c+k*t+h[j][0]*x+h[j][1]
            m,q=-c,res-k*c

            while len(h)-j>=2 and (q - h[-2][1])*(h[-2][0]-h[-1][0])<=(h[-1][1]-h[-2][1])*(h[-2][0]-m):
                h.pop()
            h.append((m,q))
        return res