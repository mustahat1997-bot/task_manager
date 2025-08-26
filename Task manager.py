print("\nWelcome to Employee Task Manager\n")
Main_User = "Qutayba"
Main_pass = "1986"
Max_Tries = 3
My_Dict={}
from datetime import date, datetime


def get_credentials():
    username = input("Input Your Name : ").strip().capitalize()
    password = input("Input Your Password : ").strip()
    return username, password

def show_menu():
    print("\nWelcome to Employee Task Manager!\n")
    print("Please select an option :\n")
    print("1. Add a New Employee")
    print("2. Add a Task to an Employee")
    print("3. Edit Task Due Date")
    print("4. Edit Task Status")
    print("5. Delete Employee with Tasks")
    print("6. View All Employees")
    print("7. View Tasks of an Employee")
    print("8. Search for a Task")
    print("9. Show Overdue Tasks")
    print("10. Filter Tasks by Status")
    print("11. Edit Employee Name")
    print("12. Save Data")
    print("0. Exit")
    
def add_employee():
    counter = 1
    while True:
        Main_Key = input(f"Enter the name of employee number {counter} : ").strip()
        My_Dict[Main_Key] = []
        print(My_Dict)
        
        choice = input("Do you want to add new employee? (y/n) : ").strip().lower()
        if choice != "y":
            break
        counter += 1
           
def add_task():
    while True:
        emp = input("This task belongs to which employee? Please enter the employee's name: ").strip()
        if emp not in My_Dict:
            print(f"Employee '{emp}' does not exist. Please add the employee first.")
            break
        
        while True:
            task = input("Enter the task description: ").strip()
            due = input("Enter the due date (YYYY-MM-DD) : ").strip()
            
            child_Dict = {
                "Task Description": task,
                "Task Due Date": due,
                "Task Status": "Pending"
            }
            
            My_Dict[emp].append(child_Dict)
            print(f"Updated tasks for {emp}: {My_Dict[emp]}")
            
            more_tasks = input("Do you want to add another task for the same employee? (y/n): ").strip().lower()
            if more_tasks != "y":
                break
        
        more_employees = input("Do you want to add a task for another employee? (y/n): ").strip().lower()
        if more_employees != "y":
            break
        print(My_Dict)

def edit_task_due_date():
    emp=input("Enter the employee's name : ").strip()
    
    if emp not in My_Dict:
        print(f"employee {emp} does not exist")
        return
    if not My_Dict[emp]:
        print(f"employee {emp} has no tasks")
        return
        
    print(f"\n Tasks for {emp} :")
    for i,task in enumerate(My_Dict[emp],start=1):
        print(f"{i}. {task['Task Description']} | Due: {task['Task Due Date']} | Status: {task['Task Status']}")
    try:
        choice=int(input("\nEnter the task number you want to edit: "))
        if 1<=choice<=len(My_Dict[emp]):
            new_due=input("Enter the new due date (YYYY-MM-DD): ")
            My_Dict[emp][choice-1]=new_due
            print("\n Task due date updated successfully!")
            print(f"Updated tasks for {emp}: {My_Dict[emp]}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
    
def edit_task_status():
    emp = input("Enter the employee name whose task status you want to edit: ").strip()
    
    if emp not in My_Dict:
        print(f"The employee '{emp}' does not exist.")
        return
    
    if not My_Dict[emp]:
        print(f"The employee '{emp}' does not have any task.")
        return
    
    for i, task in enumerate(My_Dict[emp], start=1):
        print(f"{i}. {task['Task Description']} | Due: {task['Task Due Date']} | Status: {task['Task Status']}")
    
    try:
        choice = int(input("Enter the number of the task you want to edit status for: "))
        
        if 1 <= choice <= len(My_Dict[emp]):
            new_status = input("Enter the new task status (completed/Inprogress): ").strip()
            My_Dict[emp][choice - 1]['Task Status'] = new_status
            print("\nTask status updated successfully!")
            print(f"Updated tasks for {emp}: {My_Dict[emp]}")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")         

def delete_emp_with_task():
    emp = input("Enter the employee name that you want to delete with tasks: ").strip()
    
    if emp not in My_Dict:
        print(f"The employee '{emp}' does not exist.")
        return
    
    print(f"\nTasks for {emp} before deletion:")
    for i, task in enumerate(My_Dict[emp], start=1):
        print(f"{i}. {task['Task Description']} | Due: {task['Task Due Date']} | Status: {task['Task Status']}")
    
    My_Dict.pop(emp)
    print(f"\nThe employee '{emp}' and all their tasks have been deleted successfully.")

def view_employees():
    print("All employees: \n")
    for i,emp in enumerate(My_Dict,start=1):
        print(f"{i}. {emp}")

def view_employees_tasks():       
    print("All Tasks for employees: \n")
    for name, tasks in My_Dict.items():
        if not tasks:
            print(f"{name}  =>  No tasks assigned")
        else:
            for i, task in enumerate(tasks, start=1):
                print(f"{name}  =>  {i}. {task['Task Description']} | Due: {task['Task Due Date']} | Status: {task['Task Status']}")

def search_task():
    task = input("Enter the task description that you want to find: ").strip()
    found=False
    for emp,tasks in My_Dict.items():
        for t in tasks:
            if t['Task Description'].lower()==task.lower():
                print(f"Found in {emp} : {t['Task Description']} - Due {t['Task Due Date']} - Status {t['Task Status']} ")
                found=True
    if not found:
        print("Task does not exist.")

def overdue_task():
    today=date.today()
    found=False
    for emp,tasks in My_Dict.items():
        for t in tasks:
            due_date=datetime.strptime(t['Task Due Date'].strip(),"%Y-%m-%d").date()
            if t['Task Status'].lower()!="Completed".lower() and due_date<today:
                print(f"{emp} => {t['Task Description']} - Due: {t['Task Due Date']} - Status: {t['Task Status']}")
                found=True
    if not found:
        print("No overdue tasks found.")      

def filter_task_status():
    status = input("Enter task status that you want to filter (pending/completed/inprogress): ").strip().lower()
    found = False
    for emp, tasks in My_Dict.items():
        for t in tasks:
            if t['Task Status'].lower() == status:
                print(f"{emp} => {t['Task Description']} - Due: {t['Task Due Date']} - Status: {t['Task Status']}")
                found = True
    if not found:
        print(f"There are no tasks with status '{status}'.")

            
            
    
    
while Max_Tries > 0:
    Input_User, Input_Pass = get_credentials()

    if Input_User == Main_User and Input_Pass == Main_pass:
        while True:
            show_menu()
            choice=input("Enter your choice : ")
            if choice=="1":
                add_employee()
            elif choice=="2":
                add_task()
            elif choice=="3":
                edit_task_due_date()
            elif choice=="4":
                edit_task_status()
            elif choice=="5":
                delete_emp_with_task()
            elif choice=="6":
                view_employees()
            elif choice=="7":
                view_employees_tasks()
            elif choice=="8":
                search_task()
            elif choice=="9":
                overdue_task()
            elif choice=="10":
                filter_task_status()
                
            input("\nPress Enter to return to the menu...")       
              
    else:
        Max_Tries -= 1
        print(f"Login failed, Please try again. You have {Max_Tries} tries left.")

else:
    print("Sorry, all tries finished")
    
 
 
             


 
        
        

    

