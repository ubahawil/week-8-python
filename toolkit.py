# Tool 1: Lets the user add tasks, view current tasks, or clear all tasks using a list.
def todo_list_tool(tasks):
    print("\n--- To-Do List ---")
    print("a. Add a task")
    print("v. View tasks")
    print("c. Clear all tasks")
    action = input("Choose an action (a/v/c): ").strip().lower()

    if action == "a":
        task = input("Enter a new task: ").strip()
        if task:
            tasks.append(task)
            print(f"Added '{task}'! You now have {len(tasks)} task(s).")
        else:
            print("Task cannot be empty.")
    elif action == "v":
        if not tasks:
            print("Your to-do list is currently empty.")
        else:
            print("Your current tasks:")
            for index, item in enumerate(tasks, start=1):
                print(f"  {index}. {item}")
    elif action == "c":
        tasks.clear()
        print("All tasks have been cleared.")
    else:
        print("That's not a valid to-do action, returning to the main menu.")


# Tool 2: Checks a learner's score using conditionals and prints a pass/fail result.
def pass_fail_checker():
    print("\n--- Pass / Fail Checker ---")
    raw_score = input("Enter the score (0-100): ").strip()
    try:
        score = float(raw_score)
        if score < 0 or score > 100:
            print(f"Score {score} is out of range. Please enter a number from 0 to 100.")
        elif score >= 50:
            print(f"Score: {score} — Passed! Great work.")
        else:
            print(f"Score: {score} — Failed. Keep practicing, you've got this!")
    except ValueError:
        print(f"'{raw_score}' is not a valid number.")


# Tool 3: Counts down from a starting number using a loop and f-strings.
def countdown_timer():
    print("\n--- Countdown Timer ---")
    raw_start = input("Enter a starting number (e.g., 5): ").strip()
    try:
        count = int(raw_start)
        if count <= 0:
            print(f"Please enter a positive number greater than 0 (you entered {count}).")
            return
        while count >= 1:
            print(f"Countdown: {count}...")
            count -= 1
        print("Blast off! Timer finished.")
    except ValueError:
        print(f"'{raw_start}' is not a whole number.")


def main():
    print("Welcome to the Personal Mini-Toolkit!")
    tasks = []

    while True:
        print("\n=== PERSONAL MINI-TOOLKIT ===")
        print("1. To-Do List")
        print("2. Pass / Fail Checker")
        print("3. Countdown Timer")
        print("4. Quit")

        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            todo_list_tool(tasks)
        elif choice == "2":
            pass_fail_checker()
        elif choice == "3":
            countdown_timer()
        elif choice == "4":
            print("Thanks for using the Personal Mini-Toolkit. Goodbye!")
            break
        else:
            print(f"'{choice}' is not on the menu. Please choose a number from 1 to 4.")


if __name__ == "__main__":
    main()
