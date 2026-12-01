import heapq
import math

def merge_sort(items, key=lambda x: x):
    if len(items) <= 1:
        return items[:]
    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]


def zero_one_knapsack(items, capacity):
    if capacity < 0:
        raise ValueError("Capacity cannot be negative.")
    if any(int(x["weight"]) <= 0 for x in items):
        raise ValueError("Parcel weights must be positive integers.")
    n = len(items)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        w, value = int(items[i-1]["weight"]), int(items[i-1]["value"])
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i-1][cap]
            if w <= cap:
                dp[i][cap] = max(dp[i][cap], value + dp[i-1][cap-w])
    chosen, cap = [], capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i-1][cap]:
            chosen.append(items[i-1])
            cap -= int(items[i-1]["weight"])
    chosen.reverse()
    weight = sum(int(x["weight"]) for x in chosen)
    return chosen, dp[n][capacity], weight


def build_graph(nodes, edges):
    graph = {str(node): [] for node in nodes}
    for edge in edges:
        u, v, w = str(edge["from"]), str(edge["to"]), float(edge["distance"])
        if w < 0:
            raise ValueError("Dijkstra requires non-negative edge weights.")
        if u not in graph or v not in graph:
            raise ValueError(f"Unknown graph node in edge {u}-{v}.")
        graph[u].append((v, w))
        graph[v].append((u, w))
    return graph


def dijkstra(graph, source):
    if source not in graph:
        raise ValueError(f"Unknown source: {source}")
    dist = {node: math.inf for node in graph}
    parent = {node: None for node in graph}
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        for v, w in graph[u]:
            candidate = d + w
            if candidate < dist[v]:
                dist[v] = candidate
                parent[v] = u
                heapq.heappush(heap, (candidate, v))
    return dist, parent


def path_to(parent, source, target):
    if target == source:
        return [source]
    path, cur = [], target
    while cur is not None:
        path.append(cur)
        if cur == source:
            return path[::-1]
        cur = parent[cur]
    return []


def nearest_neighbor_tsp(graph, depot, destinations):
    remaining = sorted(set(destinations) - {depot})
    route, legs, total, current = [depot], [], 0.0, depot
    while remaining:
        dist, parent = dijkstra(graph, current)
        reachable = [x for x in remaining if math.isfinite(dist[x])]
        if not reachable:
            raise ValueError("A selected destination is unreachable.")
        nxt = min(reachable, key=lambda x: (dist[x], x))
        legs.append(path_to(parent, current, nxt))
        total += dist[nxt]
        route.append(nxt)
        remaining.remove(nxt)
        current = nxt
    if current != depot:
        dist, parent = dijkstra(graph, current)
        if not math.isfinite(dist[depot]):
            raise ValueError("Cannot return to depot.")
        legs.append(path_to(parent, current, depot))
        total += dist[depot]
        route.append(depot)
    return route, total, legs
