def degree(edges, vertex):
    deg = 0
    for v1, v2 in edges:
        if v1 == vertex or v2 == vertex:
            deg += 1
    return deg