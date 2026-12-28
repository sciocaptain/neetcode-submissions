class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        res = []

        def dfs(string, opened, closed):
            if opened == closed and opened == n:
                res.append(string)
                return
            
            #Decision to open
            if opened < n:
                string += "("
                dfs(string, opened + 1, closed)
                string = string[:-1]
            
            #Decision to close
            if closed < opened:
                string += ")"
                dfs(string, opened, closed + 1)    

        dfs("",0,0)
        return res