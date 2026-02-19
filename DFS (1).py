graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': [],
    'D': [],
    'E': []
}

visited = []  

def dfs(node):  
    
    if node not in visited:   
        
        visited.append(node)  
        
        print(node, end=" ")  
        for neighbor in graph[node]:  
            
            dfs(neighbor) 
dfs('A')
