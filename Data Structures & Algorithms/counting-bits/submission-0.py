class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = []

        def get_one(i):
            result = 0
            while i:
                result += (i & 1)
                i = i >> 1
            return result

        for i in range(n+1):
            ans.append(get_one(i))
        return ans
        