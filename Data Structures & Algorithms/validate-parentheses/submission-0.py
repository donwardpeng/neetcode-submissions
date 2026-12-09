class Solution:
    def isValid(self, s: str) -> bool:
        valid = {'(':')','{':'}','[':']'}
        stack = []
        for c in s:
            print(f'c = {c}')
            if c in valid:
                stack.append(c)
            elif len(stack) > 0:
                val = stack.pop()
                if (valid[val] != c):
                   return False
            else:
                return False
        return not stack


