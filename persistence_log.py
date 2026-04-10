import os 

FILE_NAME = "database.txt"

def add_blocker():
    """Ask user for a daily blocker and append it to the file."""
blocker = input("Write the Daily Blocker you're currently using: ")

def fetch_blockers():
    """Read and display all saved daily blockers."""
    if os.path.exists(FILE_NAME):
        print("\n📋 Saved Blockers:\n")

        with open(FILE_NAME, "r") as file:
            lines = file.readlines()
        if not lines:
            print("No blockers found.")
        else:
            for i, line in enumerate(lines, start=1):
                print(f"{i}.{line.strip()}")
            print()
    else:
        print("⚠️ No database file found. Please add a blocker first.\n")

    


def overwrite_warning():
    """Warn user before overwriting the file."""
    if os.path.exists(FILE_NAME):
        choice = input("⚠️ File already exists. Do you want to overwrite it? (yes/no): ").lower()

        if choice == "yes":
            with open(FILE_NAME, "w") as file:
                file.write("")
            print("🗑️ File has been overwritten.\n")
        else:
            print("❌ Overwrite canceled.\n")
    else:
        print("No file exists yet.\n")


def menu():
    """Main menu for user interaction."""
    while True:
        print("=== Daily Blocker Logger ===")
        print("1. Add Blocker")
        print("2. Fetch Blockers")
        print("3. Overwrite File")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_blocker()
        elif choice == "2":
            fetch_blockers()
        elif choice == "3":
            overwrite_warning()
        elif choice == "4":
            print("👋 Exiting program.")
            break
        else:
            print("Invalid option. Please try again.\n")


if __name__ == "__main__":
    menu()


"""
==========================
ENGLISH PRACTICE SECTION
==========================

Protocol Selection (3-C Rule):

1. I will reach out via Slack because the file error is blocking my progress and requires immediate attention.
2. I would use Email if the issue needs formal documentation and is not urgent.
3. I would create a Jira ticket when the error requires tracking and collaboration over time.

Vocabulary Integration:

This script demonstrates Persistence by storing user input in a file using append mode. 
The Fetch functionality allows us to retrieve and display stored data efficiently. 
To prevent accidental data loss, the program includes an Overwrite warning before clearing the file. 
If an issue occurs, I would Reach out to the team using the appropriate communication channel to resolve it quickly.
"""