class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def lcm(x, y):
            return x * y // math.gcd(x, y)
        ab = lcm(a, b)
        ac = lcm(a, c)
        bc = lcm(b, c)
        abc = lcm(ab, c)
        left = 1
        right = n * min(a, b, c)
        while left < right:
            mid = (left + right) // 2
            count = mid//a + mid//b + mid//c
            count -= mid//ab
            count -= mid//ac
            count -= mid//bc
            count += mid//abc
            if count >= n:
                right = mid
            else:
                left = mid + 1
        return left