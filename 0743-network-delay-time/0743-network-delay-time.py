import heapq
class Solution:
    def networkDelayTime(self, times, n, k):
        graph=[[] for i in range(n+1)]
        for u,v,w in times:
            graph[u].append((v,w))
        heap=[(0,k)]
        dist=[float('inf')]*(n+1)
        dist[k]=0
        while heap:
            time,node=heapq.heappop(heap)
            if time >dist[node]:
                continue
            for v,w in graph[node]:
                new=time+w
                if new <dist[v]:
                    dist[v]=new
                    heapq.heappush(heap,(new,v))
        ans=max(dist[1:])
        if ans==float('inf'):
            return -1
        return ans