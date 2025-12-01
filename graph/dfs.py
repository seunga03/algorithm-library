def dfs(graph, node, visited=None):
    """
    그래프 DFS 탐색 (재귀)
    """
    if visited is None:
        visited = set()

    visited.add(node)

    for nxt in graph[node]:
        if nxt not in visited:
            dfs(graph, nxt, visited)

    return visited
