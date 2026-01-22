def bfs_traversal(adj_list, start):
    visited = []
    queue = [start]

    while queue:
        v = queue.pop(0)
        if v not in visited:
            visited.append(v)
            queue.extend(adj_list[v])

    return visited