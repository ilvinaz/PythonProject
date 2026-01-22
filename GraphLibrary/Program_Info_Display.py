from .Program_Graph_Type_Check import is_directed, is_multigraph
from .Program_Connected_Components import connected_components
from .Program_Cycle_Detector import find_cycle

def info(edges, num_vertices):
    information = {}

    information["vertices"] = num_vertices
    information["edges"] = len(edges)
    information["directed"] = is_directed(edges)
    information["multigraph"] = is_multigraph(edges)

    components = connected_components(edges, num_vertices)
    information["connected"] = len(components) == 1
    information["components"] = components

    information["has_cycle"] = find_cycle(edges, num_vertices)

    return information