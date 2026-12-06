class Solution:
    def partition(self, s: str) -> list[list[str]]:
        arr=[]
        path=[]
        def backtrack(start):
            if(start==len(s)):
                arr.append(path.copy())
                return

            for j in range(start,len(s)):
                sub=s[start:j+1]
                if(sub==sub[::-1]):
                    path.append(sub)
                    backtrack(j+1)
                    path.pop()
        backtrack(0)
        return arr