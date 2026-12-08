# Undirected: has a cycle (0-1-2-0)
undirected_cyclic = {0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2]}
# Undirected: no cycle (a tree)
undirected_acyclic = {0: [1, 2], 1: [0], 2: [0, 3], 3: [2]}

def cycle(graph,start,target,visited = None):
    if start ==None: return
    visited = set() if visited is None else visited
    print(start,end = "-")
    if len(visited)>1 and start == target: print('Cylce'); return
    visited.add(start)
    for next in graph[start]:
        cycle(graph,next,target,visited)

    print("NO Cycle")
    return


for i,val in undirected_cyclic.items():
    print(i)
    cycle(undirected_cyclic,i,i)