import src.cli as cli

def main():
    """Main function to run the To-Do application."""
    while True:
        cli.display_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            cli.add_task_flow()
            print("\n" * 50) # Clear screen simulation
        elif choice == '2':
            cli.list_tasks_flow()
            print("\n" * 50) # Clear screen simulation
        elif choice == '3':
            cli.update_task_flow()
            print("\n" * 50) # Clear screen simulation
        elif choice == '4':
            cli.toggle_task_status_flow()
            print("\n" * 50) # Clear screen simulation
        elif choice == '5':
            cli.delete_task_flow()
            print("\n" * 50) # Clear screen simulation
        elif choice == '6':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
            print("\n" * 50) # Clear screen simulation

if __name__ == "__main__":
    main()
