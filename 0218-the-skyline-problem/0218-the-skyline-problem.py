class Solution:
    def getSkyline(self, buildings):
        points=[]
        for l,r,h in buildings:
            points.append((l,-h))
            points.append((r,h))
        points.sort()
        heap=[0]
        result=[]
        prev=0
        for x, h in points:
            if h < 0:
                heapq.heappush(heap,-h)
            else:
                heap.remove(h)
                heapq.heapify(heap)
            curr=max(heap)
            if curr!=prev:
                result.append([x,curr])
                prev=curr
        return result