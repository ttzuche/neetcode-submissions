class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        # if len(tokens) == 1:
        #     return int(tokens[0])

        operators = {'+', '-', '*', '/'}
        stack = []
        for t in tokens:
            if t not in operators:
                stack.append(int(t))
            else: # operator
                if len(stack) == 1:
                    return stack[0]
                val2 = stack.pop()
                val1 = stack.pop()
                if t == '+':
                    val3 = val2 + val1
                    stack.append(val3)
                elif t == '-':
                    val3 = val1 - val2
                    stack.append(val3)
                elif t == '*':
                    val3 = val2 * val1
                    stack.append(val3)
                elif t == '/':
                    val3 = int(val1 / val2)
                    stack.append(val3)

        return stack[0]

        

