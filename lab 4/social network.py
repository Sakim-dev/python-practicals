
network = {}


def create_account(username):
    if username in network:                          
        return f"Error: User '{username}' already exists"
    network[username] = set()                      
    return f"Account '{username}' created"



def add_friend(user1, user2):
    if user1 not in network:
        return f"Error: User '{user1}' does not exist"
    if user2 not in network:
        return f"Error: User '{user2}' does not exist"
    if user1 == user2:
        return "Error: You cannot add yourself as a friend"
    if user2 in network[user1]:                    
        return f"'{user1}' and '{user2}' are already friends"
    network[user1].add(user2)                        
    network[user2].add(user1)                      
    return f"'{user1}' and '{user2}' are now friends"



def remove_friend(user1, user2):
    if user1 not in network or user2 not in network:
        return "Error: One or both users do not exist"
    if user2 not in network[user1]:                  
        return f"'{user1}' and '{user2}' are not friends"
    network[user1].discard(user2)                   
    network[user2].discard(user1)
    return f"'{user1}' and '{user2}' are no longer friends"



def view_friends(username):
    if username not in network:
        print(f"User '{username}' does not exist")
        return
    friends = network[username]
    if not friends:
        print(f"'{username}' has no friends yet.")
        return
    print(f"\n'{username}' has {len(friends)} friend(s):")
    for f in sorted(friends):                    
        print(f"  - {f}")



def are_friends(user1, user2):
    if user1 not in network:
        return False
    return user2 in network[user1]                  


def common_friends(user1, user2):
    if user1 not in network or user2 not in network:
        return set()
    return network[user1] & network[user2]           



def friends_of_friends(username):
    if username not in network:
        return set()
    fof = set()
    for friend in network[username]:
        fof |= network[friend]                       
    fof.discard(username)                            
    fof -= network[username]                       
    return fof



def menu():
    for u in ["John", "Mary", "Peter", "Jane"]:
        create_account(u)
    add_friend("John", "Mary")
    add_friend("John", "Peter")
    add_friend("John", "Jane")
    add_friend("Mary", "Peter")

    while True:
        print("\n=== Simple Social Network ===")
        print("1. Create account    2. Add friend")
        print("3. Remove friend     4. View friends")
        print("5. Are friends?      6. Common friends")
        print("7. Friends of friends 8. List all users")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            print(create_account(input("Username: ").strip()))

        elif choice == "2":
            u1 = input("First user: ").strip()
            u2 = input("Second user: ").strip()
            print(add_friend(u1, u2))

        elif choice == "3":
            u1 = input("First user: ").strip()
            u2 = input("Second user: ").strip()
            print(remove_friend(u1, u2))

        elif choice == "4":
            view_friends(input("Username: ").strip())

        elif choice == "5":
            u1 = input("First user: ").strip()
            u2 = input("Second user: ").strip()
            if are_friends(u1, u2):
                print(f"'{u1}' and '{u2}' ARE friends")
            else:
                print(f"'{u1}' and '{u2}' are NOT friends")

        elif choice == "6":
            u1 = input("First user: ").strip()
            u2 = input("Second user: ").strip()
            common = common_friends(u1, u2)
            if common:
                print(f"Common friends of '{u1}' and '{u2}': "
                      f"{', '.join(sorted(common))}")
            else:
                print(f"'{u1}' and '{u2}' have no common friends")

        elif choice == "7":
            u = input("Username: ").strip()
            fof = friends_of_friends(u)
            if fof:
                print(f"Friends of friends of '{u}': {', '.join(sorted(fof))}")
            else:
                print(f"No friends-of-friends for '{u}'")

        elif choice == "8":
            print("\nAll users and their friends:")
            for u in sorted(network):
                friends = ", ".join(sorted(network[u])) or "(none)"
                print(f"  {u}: {friends}")

        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()