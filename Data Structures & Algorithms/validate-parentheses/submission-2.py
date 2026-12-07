class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in list(s):
            if i == '(' or i == '{' or i == '[':
                stack.append(i)
            elif not stack:
                return False
            elif i == ')' and stack[-1] == '(':
                del stack[-1]
            elif i == '}' and stack[-1] == '{':
                del stack[-1]
            elif i == ']' and stack[-1] == '[':
                del stack[-1]
            else:
                return False
        if not stack:
            return True
        else:
            return False

        