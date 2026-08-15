Usage Instructions
Upon running the program, a menu will appear. Follow the on-screen prompts to select the desired action by entering the corresponding number (1-5).

1: Add a new task.

2: Display the list of all tasks.

3: Update the status of a task to 'Completed'.

4: Remove a task from your list.

5: Exit the application.

Technologies Used
Language: Python

Data Structure: Dictionary (for fast task management and state tracking)

Future Improvements
Add persistent storage (saving tasks to a file like JSON or CSV).

Add error handling for invalid user inputs (e.g., trying to delete a task that doesn't exist).

Implement search functionality.
"""

with open("README.md", "w", encoding="utf-8") as f:
f.write(readme_content)