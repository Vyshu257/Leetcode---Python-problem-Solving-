class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        stack=deque()
        seen=set()
        for i in arr:
            if i not in seen:
                seen.add(i)
                stack.append(i)
            elif i in stack:
                stack.remove(i)
        if len(stack)>=k:
            return stack[k-1]
        return ""
        