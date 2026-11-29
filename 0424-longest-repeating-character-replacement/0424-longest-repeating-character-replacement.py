
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        count = {}
        left = 0
        maxCount = 0
        result = 0

        for right in range(len(s)):
            ch = s[right]
            count[ch] = count.get(ch, 0) + 1

            maxCount = max(maxCount, count[ch])

            if (right - left + 1) - maxCount > k:
                count[s[left]] -= 1
                left += 1

            result = max(result, right - left + 1)

        return result
