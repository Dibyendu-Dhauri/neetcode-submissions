class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        arr.sort()
        ans = []
        min_dif = float('inf')
        for i in range(1,len(arr)):
            pairs = [arr[i-1],arr[i]]
            min_dif = min(min_dif,arr[i] - arr[i-1])
            ans.append(pairs)
        res = []
        for a1,a2 in ans:
            if a2 - a1 == min_dif:
                res.append([a1,a2])
        return res


