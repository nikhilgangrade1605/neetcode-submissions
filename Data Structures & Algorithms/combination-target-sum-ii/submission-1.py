class Solution:
    def solve(self,idx,target,subset,res,nums):
        if target == 0:
            res.append(subset.copy())
            return
        for i in range(idx,len(nums)):
            if i > idx and nums[i] == nums[i-1]:
                continue
            if nums[i]>target:
                break

            subset.append(nums[i])
            self.solve(i+1,target - nums[i],subset,res,nums)
            subset.pop()

    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        self.solve(0,target,[],res,candidates)
        return res