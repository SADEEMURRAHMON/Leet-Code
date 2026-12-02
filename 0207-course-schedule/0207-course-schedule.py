class Solution:
    def canFinish(self, numCourses, prerequisites):
        a = [[] for i in range(numCourses)]
        for x, y in prerequisites:
            a[y].append(x)
        visited = [0] * numCourses
        def check(i):
            if visited[i] == 1:
                return False
            if visited[i] == 2:
                return True
            visited[i] = 1
            for j in a[i]:
                if not check(j):
                    return False
            visited[i] = 2
            return True
        for i in range(numCourses):
            if not check(i):
                return False
        return True