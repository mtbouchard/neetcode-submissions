class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        map = { '[':']', '{':'}', '(':')' }

        for c in s:
            if c in ['[', '(', '{']:
                stack.append(c)
            else:
                if not stack:
                    return False
                temp = stack.pop()
                if map[temp] != c:
                    return False
        return len(stack) == 0
