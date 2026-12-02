class Solution:
    def wordBreak(self, s, wordDict):
        a = [False] * (len(s) + 1)
        a[0] = True
        for i in range(1, len(s) + 1):
            for j in range(i):
                if a[j] and s[j:i] in wordDict:
                    a[i] = True
                    break
        return a[len(s)]