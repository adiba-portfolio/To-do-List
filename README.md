## 📝 To-Do List 

This project is a desktop-based task management application built with Python and Tkinter. Core functionality is implemented, allowing users to add, prioritize, and view tasks through a simple graphical interface.
## Status

This project is still under development. Future updates will focus on integrating AI-based task prioritization and improving the overall UI/UX design.
## Overview

To-Do List is a simple desktop GUI application designed to help users manage and prioritize tasks based on importance and deadlines. It calculates task priority using a rule-based algorithm that considers urgency (time remaining until the deadline) and user-defined importance. This project focuses on practicing Python fundamentals, object-oriented design, and GUI development.

## Key Features

Add tasks with name, deadline, importance, and estimated completion time
Rule-based task prioritization using importance and urgency
Tasks sorted and displayed by priority
Simple and intuitive Tkinter-based GUI
Input validation with user-friendly error messages
Clear separation of task logic and UI logic

## Tech Stack

Language: Python 3
GUI Framework: Tkinter
Date & Time Handling: datetime

## Example Application Behavior

The application allows users to:
- Enter task details through input fields
- Add tasks using a button click
- View all tasks sorted by priority in a pop-up window
- Receive success or error messages via dialog boxes

## Task display format example:

Task Name | Deadline: YYYY-MM-DD | Importance: X | Estimated Time: Y

## Project Structure

Single-file Python application containing:
- Task class – Stores task-related data
- Prioritize_task(task) – Calculates task priority using a rule-based formula
- TaskManagerApp class – Manages the GUI and user interactions
- Main block – Initializes and runs the Tkinter application

## How to Run

1. Ensure Python 3 is installed.
2. Save the file as task_manager.py.
3. Run the application:

python task_manager.py

## Learning Goals

Practice object-oriented programming with classes
Build a GUI application using Tkinter
Apply rule-based prioritization logic
Handle user input and exceptions gracefully
