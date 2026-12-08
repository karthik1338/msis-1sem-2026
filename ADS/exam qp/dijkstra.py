import heapq

def dijkstra(graph,source):
    distance = {v:float('inf') for v in graph}
    parent = {source:None}
    distance[source] = 0
    pq = [(0,source)]

    while pq:
        du,u = heapq.heappop(pq)
        if du != distance[u]:
            continue
        for v,weight in graph[u]:
            candidate = du+weight
            if candidate<distance[v]:
                distance[v] = candidate
                parent[v] = u
                heapq.heappush(pq,(candidate,v))

        return distance,parent


graph = {
    'A': [('B', 4), ('C', 2)],
    'B': [('C', 5), ('D', 10)],
    'C': [('E', 3)],
    'D': [('F', 11)],
    'E': [('D', 4)],
    'F': [],
    'G': []                        # unreachable node
}

dist, parent = dijkstra(graph, 'A')

print(dist)