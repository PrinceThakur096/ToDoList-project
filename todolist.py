todo_list = []

def show_menu():
    print("\n" + "="*35)
    print("       TASK TRACKER DASHBOARD       ")
    print("="*35)
    print(" 1. View Current Tasks")
    print(" 2. New Task")
    print(" 3. remove task")
    print(" 4. show task")
    print(" 5. exit")
    print("="*35)

def view_tasks():
    if not todo_list:
        print("\n[!] No tasks found in your dashboard.")
        return False
    
    print("\n--- Current Activity Log ---")
    for position, item in enumerate(todo_list, start=1):
        mark = "✔" if item["status"] == "Complete" else "⏳"
        print(f" {position}. [{mark}] {item['title']}")
    return True

def add_task():
    content = input("\nWhat task needs to be done? ").strip()
    if content:
        todo_list.append({"title": content, "status": "Pending"})
        print(f"-> Added successfully: '{content}'")
    else:
        print("[!] Task content cannot be blank.")

def complete_task():
    if not view_tasks():
        return
    try:
        target = int(input("\nSelect the task ID to resolve: "))
        if 1 <= target <= len(todo_list):
            todo_list[target - 1]["status"] = "Complete"
            print(f"-> Task #{target} successfully updated to finished.")
        else:
            print("[!] Invalid ID selection.")
    except ValueError:
        print("[!] Input error: Please type an integer value.")

def delete_task():
    if not view_tasks():
        return
    try:
        target = int(input("\nSelect the task ID to wipe out: "))
        if 1 <= target <= len(todo_list):
            discarded = todo_list.pop(target - 1)
            print(f"-> Successfully erased: '{discarded['title']}'")
        else:
            print("[!] Invalid ID selection.")
    except ValueError:
        print("[!] Input error: Please type an integer value.")

def main():
    while True:
        show_menu()
        user_choice = input("Enter your selection (1-5): ").strip()
        
        if user_choice == '1':
            view_tasks()
        elif user_choice == '2':
            add_task()
        elif user_choice == '3':
            complete_task()
        elif user_choice == '4':
            delete_task()
        elif user_choice == '5':
            print("\nExiting session. Have an organized day ahead!")
            break
        else:
            print("[!] Input unrecognized. Pick an option between 1 and 5.")

if __name__ == "__main__":
    main()