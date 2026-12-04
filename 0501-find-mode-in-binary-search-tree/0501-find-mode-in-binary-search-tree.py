class Solution:
    def findMode(self, root):
        count = {}

        def dfs(node):
            if not node:
                return

            count[node.val] = count.get(node.val, 0) + 1
            dfs(node.left)
            dfs(node.right)

        dfs(root)

        mx = max(count.values())
        ans = []

        for x in count:
            if count[x] == mx:
                ans.append(x)

        return ans