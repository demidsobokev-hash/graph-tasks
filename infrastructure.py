import heapq


def dijkstra(graph, start):
    n = len(graph)

    dist = [float('inf')] * n
    dist[start] = 0

    queue = [(0, start)]

    while queue:

        current, vertex = heapq.heappop(queue)

        if current > dist[vertex]:
            continue

        for neighbor, weight in graph[vertex]:

            new_dist = current + weight

            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                heapq.heappush(queue, (new_dist, neighbor))

    return dist


if __name__ == "__main__":

    N, M = map(int, input().split())

    graph = [[] for _ in range(N)]


    for _ in range(M):

        u, v, w = map(int, input().split())

        graph[u - 1].append((v - 1, w))
        graph[v - 1].append((u - 1, w))


    best_city = 1
    best_distance = float('inf')


    for city in range(N):

        distances = dijkstra(graph, city)

        max_distance = max(distances)


        if max_distance < best_distance:
            best_distance = max_distance
            best_city = city + 1


    print(best_city)
