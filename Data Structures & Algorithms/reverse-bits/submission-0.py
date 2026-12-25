class Solution:
    def reverseBits(self, n: int) -> int:
        count = 31
        ans = 0
        while n > 0:
            bit = n & 1
            n = n >> 1
            if bit:
                ans += 2**count
            count -= 1
        return ans
        