class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        def backtrack(ind,subset):
            if ind == len(nums):
                res.append(subset[:])
                return
            subset.append(nums[ind])
            backtrack(ind+1,subset)
            subset.pop()
            backtrack(ind+1,subset)
        backtrack(0,[])
        return res