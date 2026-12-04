import heapq

class Solution:
    def maxProbability(self, n, edges, succProb, start, end):
        graph = [[] for i in range(n)]

        for i in range(len(edges)):
            a, b = edges[i]
            graph[a].append((b, succProb[i]))
            graph[b].append((a, succProb[i]))

        prob = [0] * n
        prob[start] = 1
        q = [(-1, start)]

        while q:
            p, node = heapq.heappop(q)
            p = -p

            if node == end:
                return p

            if p < prob[node]:
                continue

            for v, w in graph[node]:
                new = p * w

                if new > prob[v]:
                    prob[v] = new
                    heapq.heappush(q, (-new, v))

        return 0