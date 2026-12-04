class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        stack = []
        ops = ["+", "-", "/", "*"]

        for val in tokens:
            if val not in ops:
                stack.append(int(val))
            elif val in ops:
                if len(stack) < 2:
                    return None
                b = stack.pop()
                a = stack.pop()
                if val == "+":
                    stack.append(a + b)
                elif val == "-":
                    stack.append(a - b)
                elif val == "*":
                    stack.append(a * b)
                elif val == "/":
                    stack.append(int(a / b))
        return stack[0]