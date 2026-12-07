class Solution:
    def isValid(self, s: str) -> bool:
        # Cleaner solution with dictionary
        stack = []
        parentheses = { ")" : "(", "]" : "[", "}" : "{" }

        for i in s:
            if i in parentheses:
                if stack and stack[-1] == parentheses[i]:
                    del stack[-1]
                else:
                    return False
            else:
                stack.append(i)

        return len(stack) == 0     # on one line
