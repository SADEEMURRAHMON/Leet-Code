class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []

        def solve(path, remaining):
            if len(remaining) == 0:
                result.append(path)
                return

            for i in range(len(remaining)):
                solve(path + [remaining[i]], remaining[:i] + remaining[i+1:])

        solve([], nums)
        return result