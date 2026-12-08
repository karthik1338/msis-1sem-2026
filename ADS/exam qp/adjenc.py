vertices = ['A', 'B', 'C', 'D']

matrix = [
    [0, 1, 1, 0],
    [1, 0, 0, 1],
    [1, 0, 0, 1],
    [0, 1, 1, 0]
]

map = {}
for i in range(len(matrix)):
    list = []
    for j in range(len(matrix[i])):
        if matrix[i][j] == 1:
            list.append(vertices[j])
    map[vertices[i]] = list

print(map)
