import math

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        # Precompute least common multiples (LCM) for pairs and the triplet
        ab = math.lcm(a, b)
        ac = math.lcm(a, c)
        bc = math.lcm(b, c)
        abc = math.lcm(a, b, c)
        
        def count_ugly(x: int) -> int:
            # Inclusion-exclusion principle to count multiples <= x
            return (x // a) + (x // b) + (x // c) - (x // ab) - (x // ac) - (x // bc) + (x // abc)
        
        left, right = 1, 2 * 10**9
        
        while left < right:
            mid = left + (right - left) // 2
            if count_ugly(mid) >= n:
                right = mid
            else:
                left = mid + 1
                
        return left
