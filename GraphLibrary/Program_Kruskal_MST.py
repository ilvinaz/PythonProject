def kruskal_mst(edges, num_vertices):
    parent = [i for i in range(num_vertices + 1)]

    def find(v):
        while parent[v] != v:
            v = parent[v]
        return v

    def union(v1, v2):
        root1 = find(v1)
        root2 = find(v2)
        parent[root2] = root1

    mst = []

    edges_sorted = sorted(edges, key=lambda x: x[2])

    for v1, v2, w in edges_sorted:
        if find(v1) != find(v2):
            union(v1, v2)
            mst.append((v1, v2, w))

    return mst