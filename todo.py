# ==============================================================================
# TO-DO LIST APPLICATION IN PYTHON
# ==============================================================================
# This program manages a list of tasks. You can add tasks, view tasks, mark tasks
# as complete, and delete tasks. All tasks are saved automatically to a text file
# called "tasks.txt" so they are persistent even when the program is closed.
# Every line of code has a detailed explanation above it so you can learn Python!

# Import the os module so we can check if files exist on our computer
import os

# Define a function to load tasks from a text file named tasks.txt
def load_tasks():
    # Create an empty list that will hold all our task dictionaries
    tasks = []
    # Check if the file tasks.txt exists in the current folder
    if os.path.exists("tasks.txt"):
        # Open tasks.txt in read mode ('r') so we can read its contents
        with open("tasks.txt", "r") as file:
            # Loop through the file line by line
            for line in file:
                # Remove extra spaces or newlines at the start and end of the line
                stripped_line = line.strip()
                # Check if the line is not empty to avoid reading blank lines
                if stripped_line:
                    # Split the line by the pipe symbol '|' into a name and status
                    parts = stripped_line.split("|")
                    # Check if the split successfully gave us exactly two parts
                    if len(parts) == 2:
                        # Store the first part (index 0) in a variable for task name
                        task_name = parts[0]
                        # Store the second part (index 1) in a variable for status
                        task_status = parts[1]
                        # Create a task dictionary with name and status keys
                        task_dict = {"name": task_name, "status": task_status}
                        # Add the task dictionary to our list of tasks
                        tasks.append(task_dict)
    # Return the completed list of tasks back to the program
    return tasks

# Define a function to save tasks to the tasks.txt file
def save_tasks(tasks):
    # Open tasks.txt in write mode ('w') which will create it or overwrite it
    with open("tasks.txt", "w") as file:
        # Loop through each task dictionary in our list of tasks
        for task in tasks:
            # Create a line of text combining the task name, a '|' separator, and the status
            line_to_save = f"{task['name']}|{task['status']}\n"
            # Write the formatted line of text to our text file
            file.write(line_to_save)

# Define a function to add a new task to our list
def add_task(tasks):
    # Display a visual divider to separate the add action in the output
    print("\n--- Add a New Task ---")
    # Ask the user to type the name of the task and store it in a variable
    task_name = input("Enter the task name: ")
    # Strip any extra spacing from the task name to clean it up
    cleaned_name = task_name.strip()
    # Check if the user entered nothing or only spaces
    if not cleaned_name:
        # Show an error message telling them they cannot add a blank task
        print("Error: Task name cannot be empty!")
        # Stop this function early and go back to the menu
        return
    # Create a new dictionary for the task with name and status 'incomplete'
    new_task = {"name": cleaned_name, "status": "incomplete"}
    # Add our new task dictionary to the list of tasks
    tasks.append(new_task)
    # Call the save_tasks function to save the updated list to tasks.txt
    save_tasks(tasks)
    # Show a success message confirming the task was added
    print(f"Success: '{cleaned_name}' has been added to your list!")

# Define a function to display all tasks in a nice format
def view_tasks(tasks):
    # Display a header for the view section
    print("\n--- Current To-Do List ---")
    # Check if the list of tasks is empty
    if not tasks:
        # Print a message informing the user that there are no tasks yet
        print("Your list is currently empty. Add some tasks first!")
        # Return False to tell other functions that no tasks are available
        return False
    # Loop through the list of tasks, getting the index (number) and task dict
    for index, task in enumerate(tasks, start=1):
        # Determine the display status symbol (checked box for complete, empty for incomplete)
        status_symbol = "[Complete]" if task["status"] == "complete" else "[Incomplete]"
        # Print the task number, task name, and its status symbol in a clean format
        print(f"  {index}. {task['name']} - {status_symbol}")
    # Return True to indicate that tasks were successfully displayed
    return True

# Define a function to mark a task as complete
def mark_task_complete(tasks):
    # Display a header for the complete task section
    print("\n--- Mark Task as Complete ---")
    # Call view_tasks to show the list and check if there are tasks to modify
    has_tasks = view_tasks(tasks)
    # If the list is empty, stop the function and return to the main menu
    if not has_tasks:
        # Stop executing the function
        return
    # Use try-except to handle cases where the user doesn't type a valid number
    try:
        # Prompt the user for the task number to mark complete and convert to integer
        selection_input = input("Enter the number of the task to mark as complete: ")
        # Convert the user input string into an integer (whole number)
        choice = int(selection_input)
        # Check if the number is out of bounds (less than 1 or greater than length of tasks)
        if choice < 1 or choice > len(tasks):
            # Print an error message for an out-of-range task number
            print(f"Error: Please enter a number between 1 and {len(tasks)}!")
            # Stop executing the function
            return
        # Get the task dictionary from the list (remember lists start at index 0, so subtract 1)
        selected_task = tasks[choice - 1]
        # Change the selected task's status from 'incomplete' to 'complete'
        selected_task["status"] = "complete"
        # Call save_tasks to save the completed status to our tasks.txt file
        save_tasks(tasks)
        # Print a success message showing which task was marked complete
        print(f"Success: Marked '{selected_task['name']}' as complete!")
    # Catch errors if the user typed text or letters instead of a number
    except ValueError:
        # Print a clean error message telling the user they must input a number
        print("Error: Invalid input! Please enter a valid task number (e.g., 1, 2, etc.).")

# Define a function to delete a task from the list
def delete_task(tasks):
    # Display a header for the delete task section
    print("\n--- Delete a Task ---")
    # Call view_tasks to show the list and check if there are tasks to delete
    has_tasks = view_tasks(tasks)
    # If the list is empty, stop the function and return to the main menu
    if not has_tasks:
        # Stop executing the function
        return
    # Use try-except to handle cases where the user doesn't type a valid number
    try:
        # Prompt the user for the task number to delete and convert to integer
        selection_input = input("Enter the number of the task to delete: ")
        # Convert the user input string into an integer (whole number)
        choice = int(selection_input)
        # Check if the number is out of bounds (less than 1 or greater than length of tasks)
        if choice < 1 or choice > len(tasks):
            # Print an error message for an out-of-range task number
            print(f"Error: Please enter a number between 1 and {len(tasks)}!")
            # Stop executing the function
            return
        # Remove the selected task from the list and store the removed task dictionary
        removed_task = tasks.pop(choice - 1)
        # Call save_tasks to update our tasks.txt file with the remaining tasks
        save_tasks(tasks)
        # Print a success message showing which task was successfully deleted
        print(f"Success: Deleted '{removed_task['name']}' from your list!")
    # Catch errors if the user typed text or letters instead of a number
    except ValueError:
        # Print a clean error message telling the user they must input a number
        print("Error: Invalid input! Please enter a valid task number (e.g., 1, 2, etc.).")

# Define the main function that runs when the program starts
def main():
    # Load all tasks from the text file tasks.txt and store them in tasks list
    tasks = load_tasks()
    # Start a while loop to keep the menu running until the user quits
    while True:
        # Print an empty line to make the terminal look cleaner
        print()
        # Print the menu header to start our display
        print("=== To-Do List Application ===")
        # Print the first option for adding a task
        print("1. Add Task")
        # Print the second option for viewing tasks
        print("2. View All Tasks")
        # Print the third option for marking a task as complete
        print("3. Mark Task as Complete")
        # Print the fourth option for deleting a task
        print("4. Delete Task")
        # Print the fifth option for quitting the application
        print("5. Quit")
        # Prompt the user for their menu choice
        user_choice = input("Enter your choice (1-5): ")
        # Clean up any extra whitespace from the user's input
        choice = user_choice.strip()
        # Check if the user selected menu option 1 (Add Task)
        if choice == "1":
            # Call the add_task function and pass the list of tasks
            add_task(tasks)
        # Check if the user selected menu option 2 (View Tasks)
        elif choice == "2":
            # Call the view_tasks function and pass the list of tasks
            view_tasks(tasks)
        # Check if the user selected menu option 3 (Mark Task Complete)
        elif choice == "3":
            # Call the mark_task_complete function and pass the list of tasks
            mark_task_complete(tasks)
        # Check if the user selected menu option 4 (Delete Task)
        elif choice == "4":
            # Call the delete_task function and pass the list of tasks
            delete_task(tasks)
        # Check if the user selected menu option 5 (Quit)
        elif choice == "5":
            # Print a friendly exit message
            print("\nThank you for using the To-Do List application! Goodbye!")
            # Stop the while loop, which ends the program execution
            break
        # If the user entered anything else, handle it as an invalid option
        else:
            # Print a friendly error message telling them to select a number from 1 to 5
            print("Error: Invalid choice! Please select a number from 1 to 5.")

# Check if this script is being run directly by Python (not imported elsewhere)
if __name__ == "__main__":
    # Start our program by calling the main function
    main()
