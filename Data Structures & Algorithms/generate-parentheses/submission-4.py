class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def isValid(paran):
            op = cl = 0
            for i in paran:
                if i == "(":
                    op += 1
                else:
                    cl += 1
                if cl > op:
                    return False
            return True

        def dfs(curr,op,cl):
            if op > n or cl > n:
                return
            if len(curr) == 2 * n:
                if isValid("".join(curr)):
                    res.append("".join(curr))
                return
            curr.append("(")
            dfs(curr, op + 1, cl)
            curr.pop()
            curr.append(")")
            dfs(curr, op, cl + 1)
            curr.pop()
        dfs([],0,0)
        return res
        

        