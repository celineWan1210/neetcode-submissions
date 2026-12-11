class Solution:
    def isValid(self, s: str) -> bool:
        mapParen = {"}" : "{", "]" : "[", ")" : "("}
        stack = []

        for paren in s:
            print(paren, stack)
            if paren in "{([":
                stack.append(paren)
            else:
                if stack and mapParen[paren] == stack[-1]:
                    stack.pop()
                else:
                    return False

        if len(stack) == 0: 
            return True
        else: 
            return False