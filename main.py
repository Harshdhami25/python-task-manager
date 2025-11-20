from src.database import Database
from src.task_manager import TaskManager

def menu():
    print("\n===== TASK MANAGER =====")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Mark as Completed")
    print("4. Delete Task")
    print("5. Search Task")
    print("6. Exit")
    return input("Choose an option: ")

def main():
    db = Database()
    tm = TaskManager(db)

    while True:
        option = menu()

        if option == "1":
            title = input("Title: ")
            description = input("Description: ")
            priority = input("Priority (Low/Medium/High): ")
            print(tm.add_task(title, description, priority))

        elif option == "2":
            tasks = tm.list_tasks()
            for t in tasks:
                print("\nTitle:", t["title"])
                print("Description:", t["description"])
                print("Priority:", t["priority"])
                print("Completed:", t["completed"])
                print("Created At:", t["created_at"])

        elif option == "3":
            title = input("Enter task title: ")
            print(tm.mark_completed(title))

        elif option == "4":
            title = input("Enter task title: ")
            print(tm.delete_task(title))

        elif option == "5":
            keyword = input("Enter keyword: ")
            results = tm.search(keyword)
            for t in results:
                print("\n→", t["title"])

        elif option == "6":
            print("Exiting...")
            break

        else:
            print("Invalid option!")

if __name__ == "__main__":
    main()
