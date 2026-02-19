# BFS using simple dictionary graph

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': [],
    'D': [],
    'E': []
}

visited = []        # To keep track of visited nodes
queue = []          # Queue for BFS

start = 'A'         # Starting node

# Add start node
visited.append(start)
queue.append(start)

while queue:
    node = queue.pop(0)      # Remove first element
    print(node, end=" ")

    for neighbor in graph[node]:
        if neighbor not in visited:
            visited.append(neighbor)
            queue.append(neighbor)
