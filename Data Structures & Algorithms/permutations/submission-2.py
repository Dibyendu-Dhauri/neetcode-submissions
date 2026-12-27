class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        def backtrack(used,candidate):
            if len(candidate) == len(nums):
                res.append(candidate[:])
                return
            
            for num in nums:
                if num not in used:
                    candidate.append(num)
                    used.add(num)

                    backtrack(used,candidate)

                    candidate.pop()
                    used.remove(num)
        backtrack(set(),[])
        return res