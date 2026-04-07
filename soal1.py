import networkx as nx
G = nx.Graph()
edges = [
    ("Arad", "Zerind", 75), ("Arad", "Sibiu", 140), ("Arad", "Timisoara", 118),
    ("Zerind", "Oradea", 71),
    ("Oradea", "Sibiu", 151),
    ("Sibiu", "Fagaras", 99), ("Sibiu", "Rimnicu Vilcea", 80),
    ("Timisoara", "Lugoj", 111),
    ("Lugoj", "Mehadia", 70),
    ("Mehadia", "Drobeta", 75),
    ("Drobeta", "Craiova", 120),
    ("Craiova", "Rimnicu Vilcea", 146), ("Craiova", "Pitesti", 138),
    ("Rimnicu Vilcea", "Pitesti", 97),
    ("Fagaras", "Bucharest", 211),
    ("Pitesti", "Bucharest", 101),
    ("Bucharest", "Giurgiu", 90),
    ("Bucharest", "Urziceni", 85),
    ("Urziceni", "Hirsova", 98), ("Urziceni", "Vaslui", 142),
    ("Hirsova", "Eforie", 86),
    ("Vaslui", "Iasi", 92),
    ("Iasi", "Neamt", 87)
]

G.add_weighted_edges_from(edges)
all_shortest_paths = dict(nx.all_pairs_dijkstra_path(G))
print(f"Total Kota (Node): {G.number_of_nodes()}")
print(f"Total Jalan (Edge): {G.number_of_edges()}")
print("-" * 30)

start_city = "Arad"
destinations = ["Bucharest", "Eforie", "Neamt"]
print(f"Contoh Lintasan Terpendek dari {start_city}:")
for dest in destinations:
    path = all_shortest_paths[start_city][dest]
    print(f"Ke {dest}: {' -> '.join(path)}")
