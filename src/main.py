import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.services.task_service import TaskService
from src.cli.menu import ConsoleMenu


def main():
    """Main application entry point"""
    print("Welcome to the Todo List Application!")
    print("This is an in-memory console application.")
    print("All data will be lost when the application exits.")

    task_service = TaskService()
    menu = ConsoleMenu(task_service)

    while True:
        menu.display_menu()
        choice = menu.get_user_choice()

        if choice == '1':
            menu.add_task()
        elif choice == '2':
            menu.view_task_list()
        elif choice == '3':
            menu.update_task()
        elif choice == '4':
            menu.delete_task()
        elif choice == '5':
            menu.mark_task_complete()
        elif choice == '6':
            menu.mark_task_incomplete()
        elif choice == '7':
            print("Thank you for using the Todo List Application!")
            break

        # Pause to let user see the result before showing menu again
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()