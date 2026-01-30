import tkinter as tk
from tkinter import messagebox
import pandas as pd
from sklearn.linear_model import LinearRegression
import datetime

# Task class to hold task data
class Task:
    def __init__(self, name, deadline, importance, estimated_time):
        self.name = name
        self.deadline = deadline
        self.importance = importance
        self.estimated_time = estimated_time
        self.priority = None

    def __str__(self):
        return f"{self.name} | Deadline: {self.deadline} | Importance: {self.importance} | Estimated Time: {self.estimated_time}"

# Function to calculate task priority based on importance and deadline
def prioritize_task(task):
    # Basic algorithm: priority is higher if importance is high and deadline is near
    urgency = (task.deadline - datetime.datetime.now()).days
    priority = task.importance / (urgency + 1)  # Higher importance and urgency gives higher priority
    task.priority = priority
    return task

# GUI Application for Task Management
class TaskManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Task Manager with AI Suggestions")
        self.tasks = []

        self.create_widgets()

    def create_widgets(self):
        # Create the input fields for task details
        self.task_name_label = tk.Label(self.root, text="Task Name")
        self.task_name_label.pack()
        self.task_name_entry = tk.Entry(self.root)
        self.task_name_entry.pack()

        self.deadline_label = tk.Label(self.root, text="Deadline (YYYY-MM-DD)")
        self.deadline_label.pack()
        self.deadline_entry = tk.Entry(self.root)
        self.deadline_entry.pack()

        self.importance_label = tk.Label(self.root, text="Importance (1-10)")
        self.importance_label.pack()
        self.importance_entry = tk.Entry(self.root)
        self.importance_entry.pack()

        self.estimated_time_label = tk.Label(self.root, text="Estimated Time (in hours)")
        self.estimated_time_label.pack()
        self.estimated_time_entry = tk.Entry(self.root)
        self.estimated_time_entry.pack()

        self.add_task_button = tk.Button(self.root, text="Add Task", command=self.add_task)
        self.add_task_button.pack()

        self.show_tasks_button = tk.Button(self.root, text="Show Tasks", command=self.show_tasks)
        self.show_tasks_button.pack()

    def add_task(self):
        try:
            # Get the input values
            name = self.task_name_entry.get()
            deadline = datetime.datetime.strptime(self.deadline_entry.get(), "%Y-%m-%d")
            importance = int(self.importance_entry.get())
            estimated_time = float(self.estimated_time_entry.get())

            # Create task and add to the list
            task = Task(name, deadline, importance, estimated_time)
            prioritized_task = prioritize_task(task)
            self.tasks.append(prioritized_task)

            messagebox.showinfo("Success", "Task added successfully!")
            self.clear_entries()

        except Exception as e:
            messagebox.showerror("Error", f"Invalid input: {e}")

    def show_tasks(self):
        # Sort tasks based on priority
        self.tasks.sort(key=lambda x: x.priority, reverse=True)

        # Display tasks in a message box
        tasks_str = "\n".join([str(task) for task in self.tasks])
        if tasks_str:
            messagebox.showinfo("Tasks", tasks_str)
        else:
            messagebox.showinfo("No Tasks", "No tasks to display.")

    def clear_entries(self):
        self.task_name_entry.delete(0, tk.END)
        self.deadline_entry.delete(0, tk.END)
        self.importance_entry.delete(0, tk.END)
        self.estimated_time_entry.delete(0, tk.END)


# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskManagerApp(root)
    root.mainloop()
