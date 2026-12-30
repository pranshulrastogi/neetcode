class Solution:
    def getSum(self, a: int, b: int) -> int:

        ans = 0
        count = 0
        carry = 0
        mask = (2**32-1)
        for i in range(32):
            abit = (a >> i) & 1
            bbit = (b >> i) & 1
            cur_bit = abit ^ bbit ^ carry
            carry = (abit & bbit) | (carry & (abit ^ bbit))
            if cur_bit:
                ans |= (1 << i)
        if ans > (2**31-1):
            # its negative
            ans = ~(ans ^ mask)
        return ans


        