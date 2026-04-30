import profiles
import algorithms
import network_graph
import sorting

# -------------------------------
# Friend Suggestion
# -------------------------------
def suggest_friends(user_id):
    if user_id not in profiles.users:
        print("❌ User not found")
        return []

    user_interests = set(profiles.users[user_id]["interests"])
    suggestions = []

    for other in profiles.users:
        if other != user_id and other not in network_graph.graph.get(user_id, []):
            common = user_interests.intersection(profiles.users[other]["interests"])
            score = len(common)

            if score > 0:
                suggestions.append((other, score))

    sorted_list = sorting.insertion_sort(suggestions)
    return sorted_list[:5]


# -------------------------------
# DEMO MODE
# -------------------------------
def demo():
    print("\n🚀 Running Demo Mode...\n")

    # Add Users
    profiles.add_user("u1", "Aditi", 19, ["tech", "music"])
    profiles.add_user("u2", "Riya", 20, ["sports", "music"])
    profiles.add_user("u3", "Karan", 21, ["tech", "gaming"])
    profiles.add_user("u4", "Arjun", 22, ["sports", "tech"])
    profiles.add_user("u5", "Meera", 19, ["art", "music"])
    profiles.add_user("u6", "Rahul", 23, ["gaming", "tech"])

    print("\n👤 Sample Users Added\n")

    # Friendships
    network_graph.add_friendship("u1", "u2")
    network_graph.add_friendship("u1", "u3")
    network_graph.add_friendship("u2", "u4")
    network_graph.add_friendship("u3", "u5")
    network_graph.add_friendship("u4", "u6")
    network_graph.add_friendship("u5", "u6")

    print("\n🌐 Connections Created\n")

    # BFS
    print("🔍 BFS Shortest Path u1 → u6:")
    print(algorithms.bfs_shortest_path(network_graph.graph, "u1", "u6"))

    print("\n🔍 BFS Shortest Path u2 → u5:")
    print(algorithms.bfs_shortest_path(network_graph.graph, "u2", "u5"))

    # DFS
    print("\n🔎 DFS Depth 2 from u1:")
    print(algorithms.dfs_depth(network_graph.graph, "u1", 2))

    print("\n🔎 DFS Depth 3 from u1:")
    print(algorithms.dfs_depth(network_graph.graph, "u1", 3))

    # Suggestions
    print("\n🤝 Friend Suggestions for u1:")
    print(suggest_friends("u1"))


# -------------------------------
# CLI MENU
# -------------------------------
def menu():
    while True:
        print("\n===== Social Network Explorer =====")
        print("1. Add User")
        print("2. View User")
        print("3. Update User")
        print("4. Add Friendship")
        print("5. Remove Friendship")
        print("6. Show Friends")
        print("7. BFS Shortest Path")
        print("8. DFS Depth Search")
        print("9. Friend Suggestions")
        print("10. Run Demo")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            uid = input("User ID: ")
            name = input("Name: ")
            age = int(input("Age: "))
            interests = input("Interests (comma separated): ").split(",")
            profiles.add_user(uid, name, age, interests)

        elif choice == "2":
            uid = input("User ID: ")
            print(profiles.get_user(uid))

        elif choice == "3":
            uid = input("User ID: ")
            name = input("New Name: ")
            profiles.update_user(uid, {"name": name})

        elif choice == "4":
            u1 = input("User1: ")
            u2 = input("User2: ")
            network_graph.add_friendship(u1, u2)

        elif choice == "5":
            u1 = input("User1: ")
            u2 = input("User2: ")
            network_graph.remove_friendship(u1, u2)

        elif choice == "6":
            uid = input("User ID: ")
            print(network_graph.get_friends(uid))

        elif choice == "7":
            s = input("Start: ")
            g = input("Goal: ")
            print(algorithms.bfs_shortest_path(network_graph.graph, s, g))

        elif choice == "8":
            s = input("Start: ")
            d = int(input("Depth: "))
            print(algorithms.dfs_depth(network_graph.graph, s, d))

        elif choice == "9":
            uid = input("User ID: ")
            print(suggest_friends(uid))

        elif choice == "10":
            demo()

        elif choice == "0":
            print("👋 Exiting...")
            break

        else:
            print("❌ Invalid choice!")


if __name__ == "__main__":
    menu()