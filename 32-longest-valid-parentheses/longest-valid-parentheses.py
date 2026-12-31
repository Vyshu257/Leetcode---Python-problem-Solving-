class Solution:
    def longestValidParentheses(self, s: str) -> int:
        stack=deque([-1])
        count=0
        long=0
        for i in range(0,len(s)):
            if s[i]=="(":
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    long=max(long,i-stack[-1])
        return long


            
                

            

            