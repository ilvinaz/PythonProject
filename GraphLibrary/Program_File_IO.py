def load_from_file(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()

    num_vertices = int(lines[0].strip())
    edges = []

    for line in lines[1:]:
        v1, v2 = map(int, line.split())
        edges.append((v1, v2))

    return edges, num_vertices


def save_to_file(filename, edges, num_vertices):
    with open(filename, 'w') as file:
        file.write(str(num_vertices) + '\n')
        for v1, v2 in edges:
            file.write(f"{v1} {v2}\n")