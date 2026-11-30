class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        l = len(s)

        def palin(new_s):
            return new_s == new_s[::-1]

        def get_sub(i, substrings):
            if i >= l:
                result.append(substrings)
            else:
                for j in range(i+1, l+1):
                    new_s = s[i:j]
                    if palin(new_s):
                        get_sub(j, substrings+[new_s])
        
        get_sub(0, [])
        return result
        