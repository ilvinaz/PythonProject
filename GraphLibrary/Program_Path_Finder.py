def find_path(edges, num_vertices, start, end):
    adj = {i: [] for i in range(1, num_vertices + 1)}
    for v1, v2 in edges:
        adj[v1].append(v2)
        adj[v2].append(v1)

    visited = set()
    path = []

    def dfs(v):
        visited.add(v)
        path.append(v)

        if v == end:
            return True

        for u in adj[v]:
            if u not in visited:
                if dfs(u):
                    return True

        path.pop()
        return False

    if dfs(start):
        return path
    else:
        return None