from collections import deque

def bfs(graph, start):
    """
    그래프 BFS 탐색
    graph: 인접 리스트(dict or list)
    """
    q = deque([start])
    visited = set([start])

    while q:
        node = q.popleft()
        for nxt in graph[node]:
            if nxt not in visited:
                visited.add(nxt)
                q.append(nxt)

    return visited