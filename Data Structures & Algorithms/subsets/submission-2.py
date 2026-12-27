class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        ans = []
        def backtrack(ind,curr_subset):
            if ind == len(nums):
                ans.append(curr_subset[:])
                return
            curr_subset.append(nums[ind])
            backtrack(ind+1,curr_subset)
            curr_subset.pop()
            backtrack(ind+1,curr_subset)
        backtrack(0,[])
        return ans