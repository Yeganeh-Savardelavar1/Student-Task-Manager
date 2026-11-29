
# Student Task Manager

A simple command-line application built with Python to help students organize their academic tasks, manage deadlines, track progress, and prioritize assignments.

## About the Project

Student Task Manager is a Python-based academic productivity tool designed to make task management easier for students.

The application allows users to create, edit, delete, search, and organize their assignments. It also includes a priority system that identifies overdue tasks and assignments with approaching deadlines.

This project was developed to practice fundamental Python programming concepts through a practical application.

## Features

- **Add Tasks:** Create new academic tasks with titles, subjects, and deadlines.
- **View Tasks:** Display all saved tasks and their current status.
- **Edit Tasks:** Update task information and deadlines.
- **Delete Tasks:** Remove tasks from the task list.
- **Complete Tasks:** Mark assignments as completed.
- **Sort Tasks:** Organize tasks by their deadlines.
- **Smart Priority System:** Automatically categorize unfinished tasks based on their deadlines.
- **Overdue Detection:** Identify assignments that have passed their deadlines.
- **Search Tasks:** Find tasks using keywords in their titles or subjects.
- **Subject Filtering:** Display assignments belonging to a specific subject.
- **Statistics:** View completed, pending, and overdue task counts, as well as the completion rate.
- **Data Persistence:** Save tasks to a local text file so they remain available after restarting the application.

## Technologies Used

- Python 3
- Lists
- Dictionaries
- Tuples
- Functions
- Conditional Statements
- Loops
- File Handling
- String Manipulation

## Requirements

- Python 3.8 or higher
- A code editor or terminal

No external Python libraries are required.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/student-task-manager.git
   ```

2. Navigate to the project directory:

   ```bash
   cd student-task-manager
   ```

3. Run the application:

   ```bash
   python main.py
   ```

## Project Structure

```text
student-task-manager/
│
├── main.py
├── tasks.txt
├── README.md
├── LICENSE
└── .gitignore
```

## How to Use

After launching the application, a command-line menu will appear.

Users can select an option by entering its corresponding number.

| Option | Function |
|---|---|
| 1 | Add Task |
| 2 | View All Tasks |
| 3 | Edit Task |
| 4 | Delete Task |
| 5 | Complete Task |
| 6 | Sort Tasks by Deadline |
| 7 | Smart Priority System |
| 8 | Show Overdue Tasks |
| 9 | Search Tasks |
| 10 | Filter by Subject |
| 11 | View Statistics |
| 12 | Exit |

### Date Format

All dates must follow this format:

`YYYY-MM-DD`

Example:

`2026-12-15`

The application validates date formats and checks calendar dates, including leap years.

## Priority System

The application categorizes unfinished tasks into four priority levels:

| Priority | Condition |
|---|---|
| Overdue | Deadline has passed |
| Due Today | Deadline is today |
| High Priority | Deadline is within the next 3 days |
| Normal | Deadline is more than 3 days away |

Tasks are organized according to their priority and deadlines.

## Data Storage

Tasks are stored locally in a text file named `tasks.txt`.

Each task contains:

- Title
- Subject
- Deadline
- Completion status

The application loads saved tasks when it starts and updates the file whenever task information changes.

## Limitations

- The application currently runs in the command line.
- Data is stored locally in a text file.
- The application is designed for a single user.
- Tasks are not synchronized across devices.
- The date used for priority calculations is entered manually by the user.

## Future Improvements

Potential improvements for future versions include:

- Graphical User Interface (GUI)
- Calendar integration
- Automatic date detection
- More advanced task prioritization
- Exporting task reports
- Notifications for approaching deadlines
- Database integration

## Learning Objectives

This project demonstrates the practical application of fundamental Python concepts, including:

- Data structures
- Functions and modular programming
- Loops and conditional logic
- File operations
- Basic algorithms
- Input validation
- Problem-solving

## Author

**YEGANEH SAVARDELAVAR**

---

*Student Task Manager — Version 1.0*
