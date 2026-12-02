class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        dp = {}
        def solve(s):
            if s == "":
                return [""]
            if s in dp:
                return dp[s]
            ans = []
            for word in wordDict:
                if s.startswith(word):
                    for r in solve(s[len(word):]):
                        ans.append(word + (" " + r if r else ""))
            dp[s] = ans
            return ans
        return solve(s)