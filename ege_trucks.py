import heapq


def dijkstra(graph, start):
    distances = [float('inf')] * len(graph)
    distances[start] = 0

    queue = [(0, start)]

    while queue:
        current_distance, vertex = heapq.heappop(queue)

        if current_distance > distances[vertex]:
            continue

        for neighbor, weight in graph[vertex]:
            distance = current_distance + weight

            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(queue, (distance, neighbor))

    return distances


if __name__ == "__main__":

    N, M, K, C = map(int, input().split())

    capitals = list(map(int, input().split()))

    graph = [[] for _ in range(N)]

    for _ in range(M):
        u, v, t = map(int, input().split())

        graph[u - 1].append((v - 1, t))
        graph[v - 1].append((u - 1, t))


    dist = [float('inf')] * N

    queue = []

    for city in capitals:
        dist[city - 1] = 0
        heapq.heappush(queue, (0, city - 1))


    while queue:

        time, city = heapq.heappop(queue)

        if time > dist[city]:
            continue

        for next_city, road_time in graph[city]:

            new_time = time + road_time

            if new_time < dist[next_city]:
                dist[next_city] = new_time
                heapq.heappush(queue, (new_time, next_city))


    answer = []

    for i in range(N):
        answer.append((dist[i], i + 1))


    answer.sort()

    for time, city in answer:
        print(city, time)
