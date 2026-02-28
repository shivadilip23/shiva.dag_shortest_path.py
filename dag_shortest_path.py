from collections import defaultdict, deque

# Construct DAG
graph = defaultdict(list)

edges = [
    ('A', 'B', 9),
    ('A', 'C', 4),
    ('B', 'C', 10),
    ('B', 'D', 2),
    ('B', 'E', 3),
    ('C', 'D', 2),
    ('C', 'E', 11),
    ('D', 'E', 2)
]

nodes = ['A', 'B', 'C', 'D', 'E']

for u, v, w in edges:
    graph[u].append((v, w))

# Topological Sort (Kahn's Algorithm)
def topological_sort():
    indegree = {node: 0 for node in nodes}
    
    for u in graph:
        for v, _ in graph[u]:
            indegree[v] += 1
    
    queue = deque([node for node in nodes if indegree[node] == 0])
    topo_order = []
    
    while queue:
        u = queue.popleft()
        topo_order.append(u)
        
        for v, _ in graph[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                queue.append(v)
    
    return topo_order


# Shortest Path in DAG
def shortest_path_dag(source):
    dist = {node: float('inf') for node in nodes}
    dist[source] = 0
    
    topo_order = topological_sort()
    
    for u in topo_order:
        if dist[u] != float('inf'):
            for v, weight in graph[u]:
                if dist[v] > dist[u] + weight:
                    dist[v] = dist[u] + weight
    
    return dist


def main():
    source = 'A'
    distances = shortest_path_dag(source)

    print("Shortest distances from A:")
    print("----------------------------")
    print("Node\tDistance")

    with open("dag_shortest_path.txt", "w") as f:
        f.write("Single Source Shortest Path in DAG\n")
        f.write("Source: A\n\n")
        f.write("Node\tDistance\n")
        f.write("-------------------\n")

        for node in nodes:
            print(f"{node}\t{distances[node]}")
            f.write(f"{node}\t{distances[node]}\n")

    print("\nResults saved to dag_shortest_path.txt")


if __name__ == "__main__":
    main()