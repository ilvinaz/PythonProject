def acyclic_check(edges, num_vertices):
    adj = {i: [] for i in range(1, num_vertices + 1)}
    for v1, v2 in edges:
        adj[v1].append(v2)
        adj[v2].append(v1)

    visited = set()

    def dfs(v, parent):
        visited.add(v)

        for u in adj[v]:
            if u not in visited:
                if dfs(u, v):
                    return True
            elif u != parent:
                return True

        return False

    for vertex in range(1, num_vertices + 1):
        if vertex not in visited:
            if dfs(vertex, -1):
                return False

    return True