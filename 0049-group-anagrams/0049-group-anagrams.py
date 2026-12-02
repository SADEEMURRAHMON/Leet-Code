class Solution:
    def groupAnagrams(self, strs):
        a = {}
        for i in strs:
            key = "".join(sorted(i))
            if key not in a:
                a[key] = []
            a[key].append(i)
        return list(a.values())