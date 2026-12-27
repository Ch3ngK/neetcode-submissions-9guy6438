class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # only add open parenthesis if open < n
        # only add closing parenthesis if closed < open 
        res = []

        def dfs(open, close, stack):
            if open == close == n:
                res.append("".join(stack))
                return 

            if open < n:
                stack.append("(")
                dfs(open + 1, close, stack)
                stack.pop()
            
            if close < open:
                stack.append(")")
                dfs(open, close + 1, stack)
                stack.pop()


        dfs(1, 0, ["("])
        return res