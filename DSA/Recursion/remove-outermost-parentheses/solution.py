class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        # Your code goes here
        stack = []
        n = len(s)
        i = 0

        start = 0
        res = ""

        while i < n:
            if s[i] == "(":
                stack.append(s[i])

            elif s[i] == ")":
                stack.pop()

                if not stack:
                    # start += 1
                    # while start < i:
                    #     res += s[start]
                    #     start += 1
                    # start += 1

                    res += s[start+1:i]
                    start = i + 1
            i += 1

        return res



        