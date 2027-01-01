class Solution:
    def partition(self, s: str) -> List[List[str]]:
        ans = []
        subset = []

        def check_palindrome(l,r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True

        def backtrack(i):
            if i == len(s):
                ans.append(subset[:])
                return


            for j in range(i, len(s)):
                if check_palindrome(i,j):
                    subset.append(s[i:j+1])
                    backtrack(j+1)
                    subset.pop()
        backtrack(0)
        return ans