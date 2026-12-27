class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        
        heap = [[0, 0]]  # cost, point

        visit = set()

        total_cost = 0 

        N = len(points)

        adj = { i:[] for i in range(N)}      # cost, node
            
        for i in range(N):
            x1, y1 = points[i]
            for j in range(i + 1, N):
                x2, y2 = points[j]
                dist = abs(x1-x2) + abs(y1 - y2)

                adj[i].append([dist, j])
                adj[j].append([dist, i])
            
        while len(visit) < N:
            cost, i = heapq.heappop(heap)
            if i in visit:
                continue
            total_cost += cost
            visit.add(i)
            for neiCost, nei in adj[i]:
                if nei not in visit:
                    heapq.heappush(heap, [neiCost, nei])
        return total_cost
