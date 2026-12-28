class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        xor = 0
        n = len(nums)
        for i in range(n+1):
            xor = xor ^ i
        for ele in nums:
            xor = xor ^ ele
        return xor        