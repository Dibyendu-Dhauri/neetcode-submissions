class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        mp = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }
        combination = []
        def backtrack(ind):
            if ind == len(digits):
                res.append("".join(combination))
                return

            for letter in mp[digits[ind]]:
                combination.append(letter)
                backtrack(ind+1)
                combination.pop()
        if digits:    
            backtrack(0)
        return res