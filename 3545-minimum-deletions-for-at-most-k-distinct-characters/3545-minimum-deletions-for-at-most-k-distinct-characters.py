class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f=Counter(s)
        if len(f)<=k:
            return 0
        fs=sorted(f.values())
        remove=len(f)-k
        return sum(fs[:remove])