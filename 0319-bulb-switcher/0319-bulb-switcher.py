class Solution:
    def bulbSwitch(self, n: int) -> int:
        result=0
        i=1
        while(i*i<=n):
            result+=1
            i+=1
        return result