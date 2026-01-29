users = {}            
posts = []      
post_id = 1           

def create_user():
    username = input("Username: ")
    bio = input("Short bio: ")

   
    users[username] = {
        "bio": bio,
        "followers": 0
    }

    print("User created:", username)
    print()

def write_post():
    global post_id

    username = input("Who is posting? (enter username): ")
    text = input("Write your post: ")

    
    post = {
        "id": post_id,
        "user": username,
        "text": text,
        "likes": 0
    }

    
    posts.append(post)

    print("Post created with ID", post_id)
    print()

    
    post_id += 1

def view_feed():
    if len(posts) == 0:
        print("No posts yet.\n")
        return

    for post in posts:
        print("Post ID:", post["id"])
        print("User:", post["user"])
        print("Text:", post["text"])
        print("Likes:", post["likes"])
    print()

def like_post():
    post_number = int(input("Enter the post ID to like: "))

    
    for post in posts:
        if post["id"] == post_number:
            post["likes"] += 1
            print("Post liked!")
            print()
            return

    print("Post not found.\n")


while True:
    print("1. Create a user")
    print("2. Write a post")
    print("3. View the feed")
    print("4. Like a post")
    print("5. Exit")
    print()

    choice = input("Choose a number: ")

    if choice == "1":
        create_user()
    elif choice == "2":
        write_post()
    elif choice == "3":
        view_feed()
    elif choice == "4":
        like_post()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice.\n")
