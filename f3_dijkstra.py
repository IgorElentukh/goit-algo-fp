import heapq
import networkx as nx


def dijkstra(graph: nx.Graph, start_node):
    distances = {node: float("inf") for node in graph.nodes}
    distances[start_node] = 0

    min_heap = [(0, start_node)]

    while min_heap:
        current_distance, current_node = heapq.heappop(min_heap)

        if current_distance > distances[current_node]:
            continue

        for neighbor, edge_data in graph[current_node].items():
            weight = edge_data.get("weight", 1)
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(
                    min_heap, (distance, neighbor)
                )

    return distances


if __name__ == "__main__":
    G = nx.Graph()
    G.add_edge("A", "B", weight=5)
    G.add_edge("A", "C", weight=10)
    G.add_edge("B", "D", weight=3)
    G.add_edge("C", "D", weight=2)
    G.add_edge("D", "E", weight=4)
    G.add_edge("E", "F", weight=8)
    G.add_edge("F", "G", weight=3)
    G.add_edge("E", "G", weight=10)
    G.add_edge("E", "H", weight=7)
    G.add_edge("B", "F", weight=13)
    G.add_edge("C", "H", weight=11)

    start_vertex = "A"
    shortest_paths = dijkstra(G, start_vertex)

    print(f"Найкоротші відстані від вершини '{start_vertex}':")
    print("-" * 35)
    for node, distance in sorted(shortest_paths.items()):
        print(f"До вершини {node}: відстань = {distance}")