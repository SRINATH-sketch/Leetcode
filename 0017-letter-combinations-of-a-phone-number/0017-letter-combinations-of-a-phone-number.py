from itertools import combinations
class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        letters={
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }

        path=""
        result=[]

        def paths(index):
            nonlocal path
            if index==len(digits):
                result.append(path)
                return

            res=letters[digits[index]]

            for ch in res:
                path+=ch
                paths(index+1)
                path=path[:-1]

        paths(0)
        return result