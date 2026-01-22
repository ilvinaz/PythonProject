def shortest_path_dijkstra(edges, num_vertices, start, end):
    adj = {i: [] for i in range(1, num_vertices + 1)}
    for v1, v2, w in edges:
        adj[v1].append((v2, w))
        adj[v2].append((v1, w))

    dist = {i: float('inf') for i in range(1, num_vertices + 1)}
    prev = {i: None for i in range(1, num_vertices + 1)}

    dist[start] = 0
    visited = set()

    while len(visited) < num_vertices:
        u = None
        min_dist = float('inf')

        for v in dist:
            if v not in visited and dist[v] < min_dist:
                min_dist = dist[v]
                u = v

        if u is None:
            break

        visited.add(u)

        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u

    path = []
    v = end
    while v is not None:
        path.append(v)
        v = prev[v]

    path.reverse()

    if dist[end] == float('inf'):
        return None, float('inf')

    return path, dist[end]