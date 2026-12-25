def preprocess(n, events):
    """
    n: number of vertices
    events: list of (u, v, t)

    TODO:
    Build whatever data structure your solution requires.

    Return the data structure.
    """
    t_to_graph = {}

    for u, v, t in events:
        if t not in t_to_graph:
            t_to_graph[t] = {}
        if u not in t_to_graph[t]:
            t_to_graph[t][u] = []
        if v not in t_to_graph[t]:
            t_to_graph[t][v] = []
        t_to_graph[t][u].append(v)
        t_to_graph[t][v].append(u)

    return t_to_graph


def query(data, u, t0):
    graph = {}

    for t in data:
        if t >= t0:
            for node in data[t]:

                if node not in graph:
                    graph[node] = []

                for neighbor in data[t][node]:
                    graph[node].append(neighbor)

    visited = set()

    def dfs(node):
        visited.add(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                dfs(neighbor)

    dfs(u)

    return visited


def solve():
    n, m, q = map(int, input().split())

    events = []

    for _ in range(m):
        u, v, t = map(int, input().split())
        events.append((u, v, t))

    data = preprocess(n, events)

    for _ in range(q):
        u, t0 = map(int, input().split())

        ans = query(data, u, t0)

        print(*sorted(ans))


if __name__ == "__main__":
    solve()