class Solution:
    def __init__(self):
        self.digits_to_letters= {
            "2": "abc",
            "3": "def", 
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

    def solve(self,idx,subset,res,digits):
        if idx == len(digits):
            res.append("".join(subset))
            return
        letters = self.digits_to_letters.get(digits[idx],"")

        for ch in letters:
            subset.append(ch)
            self.solve(idx+1,subset,res,digits)
            subset.pop()

    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        if not digits:
            return res

        self.solve(0,[],res,digits)
        return res        