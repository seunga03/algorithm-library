import heapq

def dijkstra(graph, start):
    """
    다익스트라 알고리즘
    graph: {node: [(cost, 이웃노드), ...]}
    """
    INF = float('inf')
    dist = {node: INF for node in graph}
    dist[start] = 0

    pq = [(0, start)]  # (거리, 노드)

    while pq:
        cost, node = heapq.heappop(pq)
        if cost > dist[node]:
            continue

        for next_cost, nxt in graph[node]:
            new_cost = cost + next_cost
            if new_cost < dist[nxt]:
                dist[nxt] = new_cost
                heapq.heappush(pq, (new_cost, nxt))

    return dist