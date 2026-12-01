class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        l = len(digits)
        d = {}
        if not digits:
            return []
        start = ord('a')
        for i in range(2, 10):
            if i != 7 and i != 9:
                d[i] = [chr(start), chr(start+1), chr(start+2)]
                start += 3
            else:
                d[i] = [chr(start), chr(start+1), chr(start+2), chr(start+3)]
                start += 4
        # print(d)
        result = []
        def comb(i, curr):
            if i >= l:
                result.append(curr)
            else:
                ch = d[int(digits[i])]
                for c in ch:
                    comb(i+1, curr+c)
        
        comb(0, "")
        return result


        