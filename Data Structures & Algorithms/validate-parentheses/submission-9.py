class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        valid_paren = {")" : "(", "]" : "[", "}" : "{"}

        for item in s:
            if item in valid_paren:
                if stack and stack[-1] == valid_paren[item]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(item)
        return True if not stack else False