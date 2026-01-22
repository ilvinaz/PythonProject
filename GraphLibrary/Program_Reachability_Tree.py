def build_reachability_tree(edges, num_vertices, start):
    adj = {i: [] for i in range(1, num_vertices + 1)}
    for v1, v2 in edges:
        adj[v1].append(v2)
        adj[v2].append(v1)

    visited = set()
    tree_edges = []

    def dfs(v):
        visited.add(v)
        for u in adj[v]:
            if u not in visited:
                tree_edges.append((v, u))
                dfs(u)

    dfs(start)

    return tree_edges