
# ==========================================
# STUDENT TASK MANAGER
# Version 1.0
# ==========================================

tasks = []

FILE_NAME = "tasks.txt"


# ==========================================
# DATE FUNCTIONS
# ==========================================

def is_leap_year(year):

    if year % 400 == 0:
        return True

    if year % 100 == 0:
        return False

    if year % 4 == 0:
        return True

    return False


def days_in_month(month, year):

    month_days = (31, 28, 31, 30, 31, 30,
                  31, 31, 30, 31, 30, 31)

    if month == 2 and is_leap_year(year):
        return 29

    return month_days[month - 1]


def valid_date(date):

    if len(date) != 10:
        return False

    if date[4] != "-" or date[7] != "-":
        return False

    year_text = date[0:4]
    month_text = date[5:7]
    day_text = date[8:10]

    if not year_text.isdigit():
        return False

    if not month_text.isdigit():
        return False

    if not day_text.isdigit():
        return False

    year = int(year_text)
    month = int(month_text)
    day = int(day_text)

    if year < 1:
        return False

    if month < 1 or month > 12:
        return False

    if day < 1 or day > days_in_month(month, year):
        return False

    return True


def date_to_number(date):

    year = int(date[0:4])
    month = int(date[5:7])
    day = int(date[8:10])

    previous_year = year - 1

    total_days = (
        previous_year * 365
        + previous_year // 4
        - previous_year // 100
        + previous_year // 400
    )

    for i in range(1, month):
        total_days += days_in_month(i, year)

    total_days += day

    return total_days


def days_between(today, deadline):

    today_number = date_to_number(today)
    deadline_number = date_to_number(deadline)

    return deadline_number - today_number


def get_today():

    while True:

        today = input("Enter today's date (YYYY-MM-DD): ")

        if valid_date(today):
            return today

        print("Invalid date. Try again.")


def get_deadline():

    while True:

        deadline = input("Deadline (YYYY-MM-DD): ")

        if valid_date(deadline):
            return deadline

        print("Invalid date. Try again.")


# ==========================================
# FILE MANAGEMENT
# ==========================================

def save_tasks():

    file = open(FILE_NAME, "w")

    for task in tasks:

        line = (
            task["title"] + "|"
            + task["subject"] + "|"
            + task["deadline"] + "|"
            + str(task["completed"]) + "\n"
        )

        file.write(line)

    file.close()


def load_tasks():

    file = open(FILE_NAME, "a")
    file.close()

    file = open(FILE_NAME, "r")

    for line in file:

        data = line.strip().split("|")

        if len(data) == 4:

            if valid_date(data[2]):

                if data[3] == "True" or data[3] == "False":

                    task = {
                        "title": data[0],
                        "subject": data[1],
                        "deadline": data[2],
                        "completed": data[3] == "True"
                    }

                    tasks.append(task)

    file.close()


# ==========================================
# INPUT FUNCTIONS
# ==========================================

def get_text(message):

    while True:

        value = input(message).strip()

        if value == "":
            print("This field cannot be empty.")
            continue

        if "|" in value:
            print("The character | is not allowed.")
            continue

        return value


def get_task_number():

    if len(tasks) == 0:
        print("No tasks available.")
        return -1

    while True:

        number = input("Enter task number: ")

        if number.isdigit():

            number = int(number)

            if number >= 1 and number <= len(tasks):
                return number - 1

        print("Invalid task number.")


# ==========================================
# ADD TASK
# ==========================================

def add_task():

    print("\n========== ADD NEW TASK ==========")

    title = get_text("Task title: ")

    subject = get_text("Subject: ")

    deadline = get_deadline()

    task = {
        "title": title,
        "subject": subject,
        "deadline": deadline,
        "completed": False
    }

    tasks.append(task)

    save_tasks()

    print("\nTask added successfully!")


# ==========================================
# DISPLAY TASKS
# ==========================================

def display_task(task, number):

    if task["completed"]:
        status = "Completed"
    else:
        status = "Pending"

    print("\n--------------------------------")
    print("Task Number:", number)
    print("Title:", task["title"])
    print("Subject:", task["subject"])
    print("Deadline:", task["deadline"])
    print("Status:", status)


def show_tasks():

    print("\n========== ALL TASKS ==========")

    if len(tasks) == 0:
        print("No tasks available.")
        return

    for i in range(len(tasks)):

        display_task(tasks[i], i + 1)

    print("\nTotal tasks:", len(tasks))


# ==========================================
# EDIT TASK
# ==========================================

def edit_task():

    print("\n========== EDIT TASK ==========")

    show_tasks()

    index = get_task_number()

    if index == -1:
        return

    task = tasks[index]

    print("\nLeave a field empty to keep its current value.")

    print("Current title:", task["title"])

    new_title = input("New title: ").strip()

    if new_title != "" and "|" not in new_title:
        task["title"] = new_title

    elif "|" in new_title:
        print("Invalid title. Old title kept.")

    print("Current subject:", task["subject"])

    new_subject = input("New subject: ").strip()

    if new_subject != "" and "|" not in new_subject:
        task["subject"] = new_subject

    elif "|" in new_subject:
        print("Invalid subject. Old subject kept.")

    print("Current deadline:", task["deadline"])

    new_deadline = input("New deadline (YYYY-MM-DD): ").strip()

    if new_deadline != "":

        if valid_date(new_deadline):
            task["deadline"] = new_deadline

        else:
            print("Invalid date. Old deadline kept.")

    save_tasks()

    print("Task updated successfully!")


# ==========================================
# DELETE TASK
# ==========================================

def delete_task():

    print("\n========== DELETE TASK ==========")

    show_tasks()

    index = get_task_number()

    if index == -1:
        return

    deleted_task = tasks.pop(index)

    save_tasks()

    print("Deleted:", deleted_task["title"])


# ==========================================
# COMPLETE TASK
# ==========================================

def complete_task():

    print("\n========== COMPLETE TASK ==========")

    show_tasks()

    index = get_task_number()

    if index == -1:
        return

    if tasks[index]["completed"]:

        print("This task is already completed.")

    else:

        tasks[index]["completed"] = True

        save_tasks()

        print("Task completed successfully!")


# ==========================================
# SORT TASKS
# ==========================================

def sort_tasks():

    print("\n========== SORT TASKS ==========")

    for i in range(len(tasks)):

        for j in range(i + 1, len(tasks)):

            if tasks[i]["deadline"] > tasks[j]["deadline"]:

                temp = tasks[i]

                tasks[i] = tasks[j]

                tasks[j] = temp

    save_tasks()

    print("Tasks sorted by deadline.")

    show_tasks()


# ==========================================
# TASK PRIORITY
# ==========================================

def calculate_priority(task, today):

    if task["completed"]:
        return (4, "Completed")

    difference = days_between(today, task["deadline"])

    if difference < 0:
        return (0, "Overdue")

    elif difference == 0:
        return (1, "Due Today")

    elif difference <= 3:
        return (2, "High Priority")

    else:
        return (3, "Normal")


def show_priorities():

    print("\n========== SMART PRIORITIES ==========")

    if len(tasks) == 0:
        print("No tasks available.")
        return

    today = get_today()

    priority_tasks = []

    for task in tasks:

        priority = calculate_priority(task, today)

        if not task["completed"]:

            priority_tasks.append(
                (
                    priority[0],
                    task["deadline"],
                    task["title"],
                    priority[1],
                    task["subject"]
                )
            )

    if len(priority_tasks) == 0:
        print("All tasks are completed!")
        return

    # Sort by priority and deadline

    for i in range(len(priority_tasks)):

        for j in range(i + 1, len(priority_tasks)):

            first = priority_tasks[i]
            second = priority_tasks[j]

            if first[0] > second[0]:

                temp = priority_tasks[i]

                priority_tasks[i] = priority_tasks[j]

                priority_tasks[j] = temp

            elif first[0] == second[0]:

                if first[1] > second[1]:

                    temp = priority_tasks[i]

                    priority_tasks[i] = priority_tasks[j]

                    priority_tasks[j] = temp

    for task in priority_tasks:

        print("\n--------------------------------")

        print("Title:", task[2])

        print("Subject:", task[4])

        print("Deadline:", task[1])

        print("Priority:", task[3])


# ==========================================
# OVERDUE TASKS
# ==========================================

def show_overdue_tasks():

    print("\n========== OVERDUE TASKS ==========")

    today = get_today()

    overdue_count = 0

    for i in range(len(tasks)):

        task = tasks[i]

        if not task["completed"]:

            if days_between(today, task["deadline"]) < 0:

                display_task(task, i + 1)

                overdue_count += 1

    if overdue_count == 0:

        print("No overdue tasks!")

    else:

        print("\nTotal overdue tasks:", overdue_count)


# ==========================================
# SEARCH TASKS
# ==========================================

def search_tasks():

    print("\n========== SEARCH TASKS ==========")

    keyword = input("Enter title or subject: ").strip().lower()

    found = 0

    for i in range(len(tasks)):

        task = tasks[i]

        if (keyword in task["title"].lower()
                or keyword in task["subject"].lower()):

            display_task(task, i + 1)

            found += 1

    if found == 0:

        print("No matching tasks found.")

    else:

        print("\nMatching tasks:", found)


# ==========================================
# FILTER BY SUBJECT
# ==========================================

def filter_by_subject():

    print("\n========== FILTER BY SUBJECT ==========")

    subject = input("Enter subject: ").strip().lower()

    found = 0

    for i in range(len(tasks)):

        if tasks[i]["subject"].lower() == subject:

            display_task(tasks[i], i + 1)

            found += 1

    if found == 0:

        print("No tasks found for this subject.")

    else:

        print("\nMatching tasks:", found)


# ==========================================
# STATISTICS
# ==========================================

def show_statistics():

    print("\n========== TASK STATISTICS ==========")

    total = len(tasks)

    completed = 0

    pending = 0

    overdue = 0

    today = get_today()

    for task in tasks:

        if task["completed"]:

            completed += 1

        else:

            pending += 1

            if days_between(today, task["deadline"]) < 0:

                overdue += 1

    print("\nTotal Tasks:", total)

    print("Completed Tasks:", completed)

    print("Pending Tasks:", pending)

    print("Overdue Tasks:", overdue)

    if total > 0:

        completion_rate = (completed / total) * 100

        print("Completion Rate:", round(completion_rate, 2), "%")


# ==========================================
# MAIN MENU
# ==========================================

def show_menu():

    print("\n")
    print("========================================")
    print("       STUDENT TASK MANAGER")
    print("========================================")

    print("1. Add Task")

    print("2. View All Tasks")

    print("3. Edit Task")

    print("4. Delete Task")

    print("5. Complete Task")

    print("6. Sort Tasks by Deadline")

    print("7. Smart Priority System")

    print("8. Show Overdue Tasks")

    print("9. Search Tasks")

    print("10. Filter by Subject")

    print("11. View Statistics")

    print("12. Exit")

    print("========================================")


def main():

    load_tasks()

    print("Welcome to Student Task Manager!")

    while True:

        show_menu()

        choice = input("Choose an option: ")

        if choice == "1":

            add_task()

        elif choice == "2":

            show_tasks()

        elif choice == "3":

            edit_task()

        elif choice == "4":

            delete_task()

        elif choice == "5":

            complete_task()

        elif choice == "6":

            sort_tasks()

        elif choice == "7":

            show_priorities()

        elif choice == "8":

            show_overdue_tasks()

        elif choice == "9":

            search_tasks()

        elif choice == "10":

            filter_by_subject()

        elif choice == "11":

            show_statistics()

        elif choice == "12":

            save_tasks()

            print("\nThank you for using Student Task Manager!")

            print("Goodbye!")

            break

        else:

            print("Invalid option. Please try again.")


# ==========================================
# PROGRAM START
# ==========================================

main()
