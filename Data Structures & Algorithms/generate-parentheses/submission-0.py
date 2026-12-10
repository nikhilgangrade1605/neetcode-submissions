class Solution:

    def solve(self,idx,tot,brac,res):
        if idx >= len(brac):
            if tot == 0:
                res.append("".join(brac))
            return
        if tot > len(brac)//2:
            return
        if tot<0:
            return 

        brac[idx] = "("
        sum = tot+1
        self.solve(idx+1,sum,brac,res)

        brac[idx] = ")"
        sum = tot-1
        self.solve(idx+1,sum,brac,res)

    def generateParenthesis(self, n: int) -> List[str]:
        brac = [""] * (n*2)
        res = []
        self.solve(0,0,brac,res)
        return res