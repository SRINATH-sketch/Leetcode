class Solution:
    def restoreIpAddresses(self, s: str) -> list[str]:
        result=[]
        arr=[]
        def backtrack(start):
            if(len(arr)==4):
                if(start==len(s)):
                    result.append(".".join(arr))
                return

            for j in range(start,min(start+3,len(s))):
                ip=s[start:j+1]
                if(len(ip)>1 and ip[0]=='0'):
                    continue
                if(int(ip)>255):
                    continue
                arr.append(ip)
                backtrack(j+1)
                arr.pop()

        backtrack(0)
        return result