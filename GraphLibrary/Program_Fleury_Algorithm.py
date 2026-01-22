def fleury_algorithm(edges, num_vertices):
    # Создаем копию графа
    graph = {i: [] for i in range(1, num_vertices + 1)}
    for v1, v2 in edges:
        graph[v1].append(v2)
        graph[v2].append(v1)

    def remove_edge(u, v):
        """Удаляет ребро из графа"""
        graph[u].remove(v)
        graph[v].remove(u)

    def add_edge(u, v):
        """Добавляет ребро в граф"""
        graph[u].append(v)
        graph[v].append(u)

    def dfs_count(v, visited):
        """Считает достижимые вершины из v"""
        stack = [v]
        visited.add(v)
        count = 0

        while stack:
            current = stack.pop()
            count += 1
            for neighbor in graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)
        return count

    def is_bridge(u, v):
        """Проверяет, является ли ребро (u, v) мостом"""
        # Если у вершины u только одно ребро, оно не может быть мостом в текущем контексте
        if len(graph[u]) == 1:
            return False

        # Считаем достижимые вершины до удаления ребра
        visited_before = set()
        count_before = dfs_count(u, visited_before)

        # Временно удаляем ребро
        graph[u].remove(v)
        graph[v].remove(u)

        # Считаем достижимые вершины после удаления
        visited_after = set()
        count_after = dfs_count(u, visited_after)

        # Восстанавливаем ребро
        graph[u].append(v)
        graph[v].append(u)

        # Если количество достижимых вершин уменьшилось, это мост
        return count_after < count_before

    # Находим стартовую вершину (вершину с нечетной степенью, если есть)
    start = 1
    odd_vertices = [v for v in graph if len(graph[v]) % 2 == 1]

    if odd_vertices:
        start = odd_vertices[0]  # начинаем с вершины с нечетной степенью
    else:
        # Ищем первую вершину с ребрами
        for v in graph:
            if len(graph[v]) > 0:
                start = v
                break

    path = []  # Будет хранить ребра эйлерова пути
    current = start

    # Пока есть ребра
    total_edges = sum(len(adj) for adj in graph.values()) // 2
    edge_count = 0

    while edge_count < total_edges:
        found = False

        # Пытаемся найти подходящее ребро
        for neighbor in graph[current]:
            # Если ребро не мост или это последнее доступное ребро
            if not is_bridge(current, neighbor) or len(graph[current]) == 1:
                # Добавляем ребро в путь
                path.append((current, neighbor))

                # Удаляем ребро из графа
                remove_edge(current, neighbor)

                # Переходим к следующей вершине
                current = neighbor
                edge_count += 1
                found = True
                break

        if not found:
            # Если не нашли подходящее ребро, берем любое
            if graph[current]:
                neighbor = graph[current][0]
                path.append((current, neighbor))
                remove_edge(current, neighbor)
                current = neighbor
                edge_count += 1
            else:
                break

    return path


# Пример использования
if __name__ == "__main__":
    # Тестовый граф (эйлеров цикл: 1-2-3-1)
    edges = [(1, 2), (2, 3), (3, 1)]
    n = 3

    print("Алгоритм Флери:")
    result = fleury_algorithm(edges, n)
    print("Эйлеров путь:", result)

    # Тестовый граф с эйлеровым путем
    edges2 = [(1, 2), (2, 3), (3, 4), (4, 2), (2, 5)]
    n2 = 5

    print("\nЭйлеров путь для второго графа:")
    result2 = fleury_algorithm(edges2, n2)
    print("Результат:", result2)