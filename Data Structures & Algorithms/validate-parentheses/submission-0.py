class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        openToClose = {"}" : "{", "]" : "[", ")" : "(" }
        for c in s:
            if c in openToClose:
                if stack and stack[-1] == openToClose[c]: #not empty  and value at the top
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False


        
        
