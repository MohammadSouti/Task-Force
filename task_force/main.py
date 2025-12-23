# Import csv module for reading and writing CSV files
import csv

# Import os module to check if files exist
import os


# -----------------------------
# Task class (represents one task)
# -----------------------------
class Task:
    def __init__(self, title, description="", done=False):
        # Store task title
        self.title = title

        # Store optional task description
        self.description = description

        # Store task status (True = done, False = not done)
        self.done = done

    def toggle_status(self):
        # Change task status (done ↔ not done)
        self.done = not self.done


# -----------------------------
# Project class (represents one project)
# -----------------------------
class Project:
    def __init__(self, project_id, name):
        # Unique ID for project
        self.project_id = project_id

        # Project name
        self.name = name

        # List of tasks belonging to this project
        self.tasks = []


# -----------------------------
# Project Manager (main controller)
# -----------------------------
class ProjectManager:
    def __init__(self):
        # CSV file names
        self.projects_file = "projects.csv"
        self.tasks_file = "tasks.csv"

        # List to store all projects
        self.projects = []

        # Load saved data from CSV files
        self.load_data()

    # -----------------------------
    # Load projects and tasks from CSV
    # -----------------------------
    def load_data(self):
        # Load projects if file exists
        if os.path.exists(self.projects_file):
            with open(self.projects_file, newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    # Create project object
                    project = Project(row["project_id"], row["project_name"])
                    self.projects.append(project)

        # Load tasks if file exists
        if os.path.exists(self.tasks_file):
            with open(self.tasks_file, newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    # Find project that task belongs to
                    for project in self.projects:
                        if project.project_id == row["project_id"]:
                            # Create task and add to project
                            task = Task(
                                row["title"],
                                row["description"],
                                row["done"] == "True"
                            )
                            project.tasks.append(task)

    # -----------------------------
    # Save projects and tasks to CSV
    # -----------------------------
    def save_data(self):
        # Save projects
        with open(self.projects_file, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["project_id", "project_name"])
            for project in self.projects:
                writer.writerow([project.project_id, project.name])

        # Save tasks
        with open(self.tasks_file, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["project_id", "title", "description", "done"])
            for project in self.projects:
                for task in project.tasks:
                    writer.writerow([
                        project.project_id,
                        task.title,
                        task.description,
                        task.done
                    ])

    # -----------------------------
    # Add a new project
    # -----------------------------
    def add_project(self):
        # Ask user for project name
        name = input("Enter project name: ")

        # Generate project ID using length of list
        project_id = str(len(self.projects) + 1)

        # Create project and add to list
        self.projects.append(Project(project_id, name))

        # Save changes
        self.save_data()

        print("Project added successfully!\n")

    # -----------------------------
    # Show all projects
    # -----------------------------
    def show_projects(self):
        # Check if no projects exist
        if not self.projects:
            print("No projects found.\n")
            return

        # Display projects
        for i, project in enumerate(self.projects, start=1):
            print(f"{i}. {project.name}")
        print()

    # -----------------------------
    # Select a project
    # -----------------------------
    def select_project(self):
        # Show available projects
        self.show_projects()

        try:
            # Ask user to choose project number
            index = int(input("Select project number: ")) - 1

            # Return selected project
            return self.projects[index]
        except (ValueError, IndexError):
            print("Invalid selection!\n")
            return None

    # -----------------------------
    # Add task to a project
    # -----------------------------
    def add_task(self):
        # Select project
        project = self.select_project()
        if not project:
            return

        # Get task details
        title = input("Task title: ")
        description = input("Task description (optional): ")

        # Create task and add to project
        project.tasks.append(Task(title, description))

        # Save changes
        self.save_data()

        print("Task added successfully!\n")

    # -----------------------------
    # Show tasks of a project
    # -----------------------------
    def show_tasks(self):
        # Select project
        project = self.select_project()
        if not project:
            return

        # Check if project has tasks
        if not project.tasks:
            print("No tasks in this project.\n")
            return

        # Display tasks
        for i, task in enumerate(project.tasks, start=1):
            status = "Done ✅" if task.done else "Not Done ❌"
            print(f"{i}. {task.title} - {status}")
        print()

    # -----------------------------
    # Toggle task status
    # -----------------------------
    def toggle_task(self):
        # Select project
        project = self.select_project()
        if not project or not project.tasks:
            return

        # Show tasks
        self.show_tasks()

        try:
            # Select task number
            index = int(input("Select task number: ")) - 1

            # Change task status
            project.tasks[index].toggle_status()

            # Save changes
            self.save_data()

            print("Task status updated!\n")
        except (ValueError, IndexError):
            print("Invalid selection!\n")

    # -----------------------------
    # Main menu
    # -----------------------------
    def run(self):
        while True:
            print("=== Project Management System ===")
            print("1. Add project")
            print("2. Show projects")
            print("3. Add task to project")
            print("4. Show project tasks")
            print("5. Change task status")
            print("6. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_project()
            elif choice == "2":
                self.show_projects()
            elif choice == "3":
                self.add_task()
            elif choice == "4":
                self.show_tasks()
            elif choice == "5":
                self.toggle_task()
            elif choice == "6":
                print("Goodbye 👋")
                break
            else:
                print("Invalid option!\n")


# -----------------------------
# Program entry point
# -----------------------------
if __name__ == "__main__":
    # Create manager object
    manager = ProjectManager()

    # Start program
    manager.run()
