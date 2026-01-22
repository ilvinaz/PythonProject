def is_hamiltonian(edges, num_vertices):
    adj = {i: [] for i in range(1, num_vertices + 1)}
    for v1, v2 in edges:
        adj[v1].append(v2)
        adj[v2].append(v1)

    def backtrack(path, visited):
        if len(path) == num_vertices:
            return True

        last = path[-1]
        for v in adj[last]:
            if v not in visited:
                visited.add(v)
                path.append(v)
                if backtrack(path, visited):
                    return True
                path.pop()
                visited.remove(v)

        return False

    for start in range(1, num_vertices + 1):
        if backtrack([start], {start}):
            return True

    return False