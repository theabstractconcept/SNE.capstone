# Graph module (Adjacency List)

graph = {}

def add_friendship(u1, u2):
    if u1 not in graph:
        graph[u1] = []
    if u2 not in graph:
        graph[u2] = []

    if u2 not in graph[u1]:
        graph[u1].append(u2)
    if u1 not in graph[u2]:
        graph[u2].append(u1)

    print(f"Friendship added: {u1} <-> {u2}")

def remove_friendship(u1, u2):
    if u2 in graph.get(u1, []):
        graph[u1].remove(u2)
    if u1 in graph.get(u2, []):
        graph[u2].remove(u1)

    print(f"Friendship removed: {u1} <-> {u2}")

def get_friends(user_id):
    return graph.get(user_id, [])