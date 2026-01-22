def dfs_traversal(adj_list, start, visited=None):
    if visited is None:
        visited = []

    visited.append(start)

    for v in adj_list[start]:
        if v not in visited:
            dfs_traversal(adj_list, v, visited)

    return visited