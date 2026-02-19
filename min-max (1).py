# Minimax Algorithm in Python (Simple Version)

def minimax(depth, nodeIndex, isMax, scores, height):
    
    # Base condition: If we reached leaf node
    if depth == height:
        return scores[nodeIndex]
    
    # If current player is MAX
    if isMax:
        return max(
            minimax(depth + 1, nodeIndex * 2, False, scores, height),
            minimax(depth + 1, nodeIndex * 2 + 1, False, scores, height)
        )
    
    # If current player is MIN
    else:
        return min(
            minimax(depth + 1, nodeIndex * 2, True, scores, height),
            minimax(depth + 1, nodeIndex * 2 + 1, True, scores, height)
        )


# Leaf node scores
scores = [3, 5, 2, 9]

# Height of the tree
height = 2

# Start minimax from root node
result = minimax(0, 0, True, scores, height)

print("Optimal value is:", result)
