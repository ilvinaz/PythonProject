from GraphLibrary.Program_File_IO import load_from_file, save_to_file
from GraphLibrary.Program_Vertex_Operations import add_vertex, remove_vertex
from GraphLibrary.Program_Edge_Operations import add_edge, remove_edge
from GraphLibrary.Program_Vertex_Degree import degree
from GraphLibrary.Program_Subgraph_Check import is_subgraph
from GraphLibrary.Program_Graph_Type_Check import is_directed, is_multigraph
from GraphLibrary.Program_Adjacency_Matrix import adjacency_matrix
from GraphLibrary.Program_Incidence_Matrix import incidence_matrix
from GraphLibrary.Program_Adjacency_List import adjacency_list
from GraphLibrary.Program_From_Matrix import from_matrix
from GraphLibrary.Program_Isomorphism_Check import is_isomorphic
from GraphLibrary.Program_Graph_Operation import union, intersection
from GraphLibrary.Program_Composition import composition
from GraphLibrary.Program_Reverse_Edges import reverse_edges
from GraphLibrary.Program_Complement import complement
from GraphLibrary.Program_Connected_Components import connected_components
from GraphLibrary.Program_Path_Finder import find_path
from GraphLibrary.Program_Cycle_Detector import find_cycle
from GraphLibrary.Program_Kruskal_MST import kruskal_mst
from GraphLibrary.Program_Graph_Dimensions import diameter, radius
from GraphLibrary.Program_Acyclic_Checker import acyclic_check
from GraphLibrary.Program_BFS_Traversal import bfs_traversal
from GraphLibrary.Program_DFS_Traversal import dfs_traversal
from GraphLibrary.Program_Eulerian_Check import is_eulerian, is_semi_eulerian
from GraphLibrary.Program_Fleury_Algorithm import fleury_algorithm
from GraphLibrary.Program_Hamiltonian_Check import is_hamiltonian
from GraphLibrary.Program_Shortest_Path import shortest_path_dijkstra
from GraphLibrary.Program_Reachability_Tree import build_reachability_tree
from GraphLibrary.Program_MaxFlow_FF import max_flow_ford_fulkerson
from GraphLibrary.Program_Augmenting_Paths import augmenting_path_method
from GraphLibrary.Program_Visualization import visualize_graph
from GraphLibrary.Program_Info_Display import info


def main():
    print("ЗАГРУЗКА ГРАФА ИЗ ФАЙЛА")
    edges, n = load_from_file("graph1.txt")
    print("Вершины:", n)
    print("Рёбра:", edges)
    print()

    print("1. ОПЕРАЦИИ С ВЕРШИНАМИ")
    edges_v, n_v = add_vertex(edges.copy(), n)
    print("После add_vertex:")
    print("Вершины:", n_v)
    print("Рёбра:", edges_v)

    edges_v, n_v = remove_vertex(edges_v, n_v, 1)
    print("После remove_vertex (1):")
    print("Вершины:", n_v)
    print("Рёбра:", edges_v)
    print()

    print("2. ОПЕРАЦИИ С РЁБРАМИ")
    edges_e = add_edge(edges.copy(), 1, 3)
    print("После add_edge (1,3):", edges_e)

    edges_e = remove_edge(edges_e, 1, 3)
    print("После remove_edge (1,3):", edges_e)
    print()

    print("3. СТЕПЕНЬ ВЕРШИНЫ")
    v = 2
    print(f"Степень вершины {v}:", degree(edges, v))
    print()

    print("4. ПРОВЕРКА ПОДГРАФА")
    sub_edges = [(1, 2), (2, 3)]
    sub_n = 3

    result = is_subgraph(sub_edges, sub_n, edges, n)
    print("Подграф:", sub_edges)
    print("Является ли подграфом:", result)


    print("5. ТИП ГРАФА")
    print("Ориентированный ли граф:", is_directed(edges))
    print("Мультиграф ли граф:", is_multigraph(edges))
    print()

    print("6. МАТРИЦА СМЕЖНОСТИ")
    adj_matrix = adjacency_matrix(edges, n)
    for row in adj_matrix:
        print(row)
    print()

    print("7. МАТРИЦА ИНЦИДЕНТНОСТИ")
    inc_matrix = incidence_matrix(edges, n)
    for row in inc_matrix:
        print(row)
    print()

    print("8. СПИСОК СМЕЖНОСТИ")
    adj_list = adjacency_list(edges, n)
    for v in adj_list:
        print(f"{v}: {adj_list[v]}")
    print()

    print("9. ПОСТРОЕНИЕ ГРАФА ИЗ МАТРИЦЫ СМЕЖНОСТИ")
    new_edges, new_n = from_matrix(adj_matrix, "adjacency")
    print("Вершины:", new_n)
    print("Рёбра:", new_edges)
    print()

    print("10. ПРОВЕРКА ИЗОМОРФИЗМА")
    edges2 = new_edges
    n2 = new_n
    print("Граф 1 рёбра:", edges)
    print("Граф 2 рёбра:", edges2)
    print("Изоморфны ли графы:", is_isomorphic(edges, n, edges2, n2))

    print()
    print("11. ОБЪЕДИНЕНИЕ И ПЕРЕСЕЧЕНИЕ ГРАФОВ")
    edges_b = [(2, 3), (3, 4)]
    n_b = 4

    u_edges, u_n = union(edges, n, edges_b, n_b)
    i_edges, i_n = intersection(edges, n, edges_b, n_b)

    print("Объединение:", u_edges)
    print("Пересечение:", i_edges)

    print()
    print("12. КОМПОЗИЦИЯ ГРАФОВ")
    comp_edges, comp_n = composition(edges, n, edges, n)
    print("Рёбра композиции:", comp_edges)

    print()
    print("13. ОБРАЩЕНИЕ РЁБЕР")
    print("Исходные рёбра:", edges)
    print("Обращённые рёбра:", reverse_edges(edges))

    print()
    print("14. ДОПОЛНЕНИЕ ГРАФА")
    comp_edges, _ = complement(edges, n)
    print("Дополнение:", comp_edges)

    print()
    print("15. КОМПОНЕНТЫ СВЯЗНОСТИ")
    print("Компоненты:", connected_components(edges, n))

    print()
    print("16. ПОИСК ПУТИ")
    print("Путь 1 → 3:", find_path(edges, n, 1, 3))

    print()
    print("17. ПРОВЕРКА ЦИКЛА")
    print("Есть ли цикл:", find_cycle(edges, n))

    print()
    print("18. МИНИМАЛЬНОЕ ОСТОВНОЕ ДЕРЕВО (КРАСКАЛ)")
    weighted_edges = [
        (1, 2, 4),
        (1, 3, 2),
        (2, 3, 5),
        (2, 4, 1)
    ]
    print("MST:", kruskal_mst(weighted_edges, 4))

    print()
    print("19. ДИАМЕТР И РАДИУС")
    print("Диаметр:", diameter(edges, n))
    print("Радиус:", radius(edges, n))

    print()
    print("20. АЦИКЛИЧНОСТЬ")
    print("Ацикличен ли граф:", acyclic_check(edges, n))

    print()
    print("21. BFS")
    print("BFS от 1:", bfs_traversal(adj_list, 1))

    print()
    print("22. DFS")
    print("DFS от 1:", dfs_traversal(adj_list, 1))
    print("ЗАГРУЗКА ГРАФА ИЗ ФАЙЛА")
    edges, n = load_from_file("graph1.txt")
    print("Вершины:", n)
    print("Рёбра:", edges)
    print()

    print("21. BFS")
    adj_list = adjacency_list(edges, n)
    print("BFS от 1:", bfs_traversal(adj_list, 1))
    print()

    print("22. DFS")
    print("DFS от 1:", dfs_traversal(adj_list, 1))
    print()

    print("23. ЭЙЛЕРОВ / ПОЛУЭЙЛЕРОВ ГРАФ")
    print("Эйлеров:", is_eulerian(edges, n))
    print("Полуэйлеров:", is_semi_eulerian(edges, n))
    print()

    print("24. АЛГОРИТМ ФЛЕРИ")
    print("Эйлеров путь:", fleury_algorithm(edges.copy(), n))
    print()

    print("25. ГАМИЛЬТОНОВ ГРАФ")
    print("Гамильтонов:", is_hamiltonian(edges, n))
    print()

    print("26. КРАТЧАЙШИЙ ПУТЬ (ДЕЙКСТРА)")
    weighted_edges = [
        (1, 2, 4),
        (1, 3, 2),
        (2, 3, 5),
        (2, 4, 1),
        (3, 5, 3),
        (4, 5, 6)
    ]
    path, dist = shortest_path_dijkstra(weighted_edges, 5, 1, 5)
    print("Путь:", path, "Длина:", dist)
    print()

    print("27. ДЕРЕВО ДОСТИЖИМОСТИ")
    print("Рёбра дерева:", build_reachability_tree(edges, n, 1))
    print()

    print("28. МАКСИМАЛЬНЫЙ ПОТОК (ФОРД–ФАЛКЕРСОН)")
    flow_edges = [
        (1, 2, 10),
        (1, 3, 5),
        (2, 3, 15),
        (2, 4, 10),
        (3, 4, 10)
    ]
    print("Макс поток:", max_flow_ford_fulkerson(flow_edges, 4, 1, 4))
    print()

    print("29. УВЕЛИЧИВАЮЩИЙСЯ ПУТЬ")
    print("Путь:", augmenting_path_method(flow_edges, 4, 1, 4))
    print()

    print("30. СОХРАНЕНИЕ ГРАФА")
    save_to_file("saved_graph.txt", edges, n)
    print("Граф сохранён в saved_graph.txt")
    print()

    print()
    print("31. ВИЗУАЛИЗАЦИЯ ГРАФА")
    visualize_graph(edges, n, "Исходный граф")

    print("32. ИНФОРМАЦИЯ О ГРАФЕ")
    graph_info = info(edges, n)
    for key in graph_info:
        print(f"{key}: {graph_info[key]}")

if __name__ == "__main__":
    main()