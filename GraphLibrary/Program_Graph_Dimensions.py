def diameter(edges, num_vertices):
    def bfs(start):
        dist = {i: -1 for i in range(1, num_vertices + 1)}
        dist[start] = 0
        queue = [start]

        while queue:
            v = queue.pop(0)
            for a, b in edges:
                if a == v and dist[b] == -1:
                    dist[b] = dist[v] + 1
                    queue.append(b)
                elif b == v and dist[a] == -1:
                    dist[a] = dist[v] + 1
                    queue.append(a)

        return max(dist.values())

    return max(bfs(v) for v in range(1, num_vertices + 1))


def radius(edges, num_vertices):
    def bfs(start):
        dist = {i: -1 for i in range(1, num_vertices + 1)}
        dist[start] = 0
        queue = [start]

        while queue:
            v = queue.pop(0)
            for a, b in edges:
                if a == v and dist[b] == -1:
                    dist[b] = dist[v] + 1
                    queue.append(b)
                elif b == v and dist[a] == -1:
                    dist[a] = dist[v] + 1
                    queue.append(a)

        return max(dist.values())

    return min(bfs(v) for v in range(1, num_vertices + 1))