# Hashing module for user profiles

users = {}

def add_user(user_id, name, age, interests):
    if user_id in users:
        print("User already exists!")
        return
    users[user_id] = {
        "name": name,
        "age": age,
        "interests": interests
    }
    print(f"User {user_id} added.")

def get_user(user_id):
    if user_id not in users:
        return "User not found"
    return users[user_id]

def update_user(user_id, new_data):
    if user_id not in users:
        print("User not found!")
        return
    users[user_id].update(new_data)
    print(f"User {user_id} updated.")