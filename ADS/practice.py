# depth for search
def dfs(graph,start,visited = None,component = None):
    if not visited : visited = set()

    print(visited)  
    visited.add(start)
    # print(start,end = " ")
    if component is not None: component.append(start)

    for next in graph[start]:
        if next not in visited:
            dfs(graph,next,visited,component)

# connected graph
def connected_graph(graph):
    visited = set()
    components = []

    for node in graph:
        if node not in visited:
            component = []

            dfs(graph,node,visited,component)
            components.append(component)
            

    # return components

# breadth for search
from collections import deque
def bfs(graph,start):
    visited = set()
    queue = deque()

    visited.add(start)
    queue.append(start)
    while queue:
        node = queue.popleft()
        print(node,end=" ")

        for next in graph[node]:
            if next not in visited:
                visited.add(next)
                queue.append(next)


graph1 = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}
graph = {
    'A': ['B', 'C'],
    'B': ['A'],
    'C': ['A'],
    'D': ['E'],
    'E': ['D', 'F'],
    'F': ['E'],
    'G': ['H'],
    'H': ['G']
}

print(connected_graph(graph))