
import networkx as nx
G = nx.Graph()
edges = [
    ("Jakarta", "Cirebon", 327),
    ("Jakarta", "Bandung", 270),
    ("Bandung", "Cirebon", 120),
    ("Bandung", "Yogyakarta", 373),
    ("Cirebon", "Semarang", 305),
    ("Cirebon", "Yogyakarta", 210),
    ("Semarang", "Yogyakarta", 109),
    ("Semarang", "Surakarta", 97),
    ("Semarang", "Surabaya", 369),
    ("Yogyakarta", "Surakarta", 60),
    ("Surakarta", "Malang", 370),
    ("Malang", "Surabaya", 94)
]

G.add_weighted_edges_from(edges)
all_shortest_paths = dict(nx.all_pairs_dijkstra_path(G))

print(f"{'='*60}")
print(f"{'DAFTAR LINTASAN TERPENDEK ANTAR KOTA':^60}")
print(f"{'='*60}\n")

for asal, tujuan_dict in all_shortest_paths.items():
    print(f"BERANGKAT DARI: {asal.upper()}")
    for tujuan, lintasan in tujuan_dict.items():
        if asal != tujuan:
            jarak_total = nx.dijkstra_path_length(G, asal, tujuan)
            rute = " -> ".join(lintasan)
            print(f"  * Ke {tujuan:12} : {rute:50} | {jarak_total} km")
    print("-" * 60)
