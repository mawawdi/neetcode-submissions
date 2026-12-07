class Solution:
    def checkValidString(self, s: str) -> bool:
        left_stack, star_stack = [], []
        for i, ch in enumerate(s):
            if ch == '(':
                left_stack.append(i)
            elif ch == '*':
                star_stack.append(i)
            else:
                if len(left_stack) > 0:
                    left_stack.pop()
                elif len(star_stack) > 0:
                    star_stack.pop()
                else:
                    return False
        
        while len(left_stack) > 0 and len(star_stack) > 0:
            left_idx = left_stack.pop()
            star_idx = star_stack.pop()
            if star_idx < left_idx:
                return False
        
        return len(left_stack) == 0