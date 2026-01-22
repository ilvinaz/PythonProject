def connected_components(edges, num_vertices):
    # строим список смежности
    adj = {i: [] for i in range(1, num_vertices + 1)}
    for v1, v2 in edges:
        adj[v1].append(v2)
        adj[v2].append(v1)

    visited = set()
    components = []

    for vertex in range(1, num_vertices + 1):
        if vertex not in visited:
            stack = [vertex]
            component = []

            while stack:
                v = stack.pop()
                if v not in visited:
                    visited.add(v)
                    component.append(v)
                    for u in adj[v]:
                        if u not in visited:
                            stack.append(u)

            components.append(component)

    return components