class Solution:
    def isValid(self, s: str) -> bool:
        # We can keep a stack with a list
        # Opening bracket means add it.
        # Closing means remove it. Must correspond to the correct pair
        brackets = {'[' : ']',
                    '(' : ')',
                    '{' : '}'}

        opening = ['(', '[', '{']
        
        # "()"
        stack = []
        for b in s:
            if b in opening: # Opening brackets
                stack.append(b)
            else: # Closing brackets
                if stack and b == brackets[stack[-1]]:
                    stack.pop()
                else:
                    return False
            
        return True if len(stack) == 0 else False