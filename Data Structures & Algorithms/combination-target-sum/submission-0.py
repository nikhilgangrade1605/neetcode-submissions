class Solution:
    def solve(self,idx,tot,subset,target,nums,res):
        if tot == target:
            res.append(subset.copy())
            return

        if tot > target:
            return

        if idx >= len(nums):
            return

        sum = tot + nums[idx]
        subset.append(nums[idx])
        self.solve(idx,sum,subset,target,nums,res)

        sum = tot
        subset.pop()
        self.solve(idx+1,sum,subset,target,nums,res)


    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        self.solve(0,0,[],target,nums,res)
        return res