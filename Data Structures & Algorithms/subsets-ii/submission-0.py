class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = set()
        l = len(nums)
        nums.sort()
        def f(i, subset):
            if i >= l:
                result.add(subset)
            else:
                f(i+1, subset+ " "+str(nums[i]))
                f(i+1, subset)
        f(0, "")
        # print(result)
        ans = []
        for ele in result:
            ele.strip()
            ans.append([int(e) for e in ele.split()])
        # result = list(set(result))
        # print(ans)
        return ans
        

        