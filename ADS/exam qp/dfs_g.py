from collections import deque
def bfs(graph,start):
    visited = set()
    queue = deque([start])
    visited.add(start)
    while queue:
        curr = queue.popleft()
        print(curr,end=',')
        for next in graph[curr]:
            if next not in visited:
                queue.append(next)
                visited.add(next)

    return visited


def dfs(graph,start,visited=None):
    if start == None: return 
    if not visited: visited = set()
    visited.add(start)
    print(start)
    for next in graph[start]:
        if next not in visited:
            dfs(graph,next,visited)

def dfs_stack(graph,start,visited=None):
    if start == None: return 
    if not visited: visited = set()
    # visited.add(start)
    stack = deque([start])
    while stack:
        curr = stack.pop()
        if curr in visited: continue
        print(curr)
        visited.add(curr)
        for next in reversed(graph[curr]):
            if next not in visited:
                stack.append(next)



graph20 = {
    0: [1, 2], 
    1: [0, 3], 
    2: [0, 3], 
    3: [1, 2, 4],
    4: [3], 
    5: [6], 
    6: [5], 
    7: []
}
# bfs(graph20,0)
dfs_stack(graph20,0)
# dfs(graph20,3)



