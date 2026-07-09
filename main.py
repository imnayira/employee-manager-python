
"""Files methods"""
def save_employees(data, file):
    for item in data:
        line = f"{item["id"]},{item["name"]},{item["department"]},{item["salary"]}"
        file.write(line+"\n")

def load_employees(file):
    dataset = []
    for line in file:
        datapoint = line.strip().split(",")
        employee = {"id" : int(datapoint[0]), "name" : datapoint[1], "department" : datapoint[2], "salary" : int(datapoint[3])}
        dataset.append(employee)
    return dataset

def save():
    with open(file_, "w") as file:
        save_employees(employees, file)

"""Handling files"""
file_ = "employees.txt"
with open(file_, "r") as file:
    employees = load_employees(file)


"--------------------------main menu methods-----------------------------------------"
def view_employees(data):
    for item in data:
        print(f"ID: {item["id"]}\nName: {item["name"]}\nDepartment: {item["department"]}\nSalary: {item["salary"]}\n")
        print("--------------------------------")

def display_employee(employee):
    employee_details = (f"Name: {employee["name"]}, ID: {employee["id"]}, Department: {employee["department"]}, Salary: {employee["salary"]}")
    return employee_details

def search_by_id(data, ID):
    for item in data:
        if item["id"] == ID:
            return item
    else:
        return None
        
def search_by_name(data, name):
    for item in data:
        if item["name"] == name:
            return item
    else:
        return None
    
def add_employee(data, ID, name, department, salary):
    new_employee = {"id":ID, "name":name, "department": department, "salary": salary}
    if search_by_id(data, ID) is None:
        data.append(new_employee)
    else:
        print("Id already exists, cannot add!")

def change_department(data, new_department, ID = None, name = None):
    employee_to_be_changed = None
    if ID is not None:
        employee_to_be_changed = search_by_id(data, ID)
    elif name is not None:
        employee_to_be_changed = search_by_name(data, name)
    if employee_to_be_changed is not None:
        employee_to_be_changed["department"] = new_department
    else:
        print("Employee not found.")

def increase_salary(data, amount_to_increase, ID=None, name=None):
    employee_to_be_increased = None
    if ID is not None:
        employee_to_be_increased = search_by_id(data, ID)
    elif name is not None:
        employee_to_be_increased = search_by_name(data, name)
    if employee_to_be_increased is not None:
        employee_to_be_increased["salary"] += amount_to_increase
    else:
        print("Employee not found.")

def delete_employee(data, ID=None, name=None):
    employee_to_be_deleted = None
    if ID is not None:
        employee_to_be_deleted = search_by_id(data, ID)
    elif name is not None:
        employee_to_be_deleted = search_by_name(data, name)
    if employee_to_be_deleted is not None:
        data.remove(employee_to_be_deleted)
    else:
        print("Employee not found.")

def main_menu():
    print("""========== Employee Manager ==========

1. View Employees
2. Search Employee
3. Add Employee
4. Update Employee
5. Delete Employee
6. Exit\n""")
    
def search_menu():
    print("""====== Search Employee ======

1. Search by ID
2. Search by Name
3. Back\n""")
    
def update_menu():
    print("""====== Update Employee ======

1. Increase Salary
2. Change Department
3. Back\n""")

while True:
    main_menu()
    choice = input("Enter the number of your choice : ")
    
    if choice == "1":
        view_employees(employees)

    elif choice == "2":
        search_menu()
        search_choice = input("Enter your choice of search : ")
        if search_choice == "1":
            try:
                ID = int(input("Enter the employee ID : "))
                the_employee_found = search_by_id(employees, ID)
                if the_employee_found is not None:
                    print(display_employee(the_employee_found))
                else:
                    print("Employee not found")
            except ValueError:
                print("Invalid input!")

        elif search_choice == "2":
            name = input("Enter the name of the employee : ")
            the_employee_found_by_name = search_by_name(employees, name)
            if the_employee_found_by_name is not None:
                print(display_employee(the_employee_found_by_name))
                
            else:
                print("Employee not found")
        
        elif search_choice == "3":
            continue

    elif choice == "3":
        try:
            ID_for_new_employee = int(input("Enter the ID for the new employee: "))
            department = input("Enter the name of the department: ")
            name_of_new_employee = input("Enter the name of the new employee: ")
            salary = int(input("Enter the salary: "))
            add_employee(employees, ID_for_new_employee, name_of_new_employee, department, salary)
            save()
        except ValueError:
            print("Invalid input , try again!")
        

    elif choice == "4":
        update_menu()
        update_choice = input("Enter your choice: ")
        if update_choice == "1":
            try:
                amount_to_increase = int(input("Enter the amount you want to increase: "))
                way_to_search = input("How would you like to detect the wanted employee?\n1- ID\n2-Name\n")
                if way_to_search == "1":
                    ID_of_increase = int(input("Enter the ID: "))
                    increase_salary(employees, amount_to_increase, ID=ID_of_increase)
                    save()

                elif way_to_search == "2":
                    name_of_increase = input("Enter the name of the employee: ")
                    increase_salary(employees, amount_to_increase, name = name_of_increase)
                    save()

                else:
                    print("Invalid choice")
            except ValueError:
                print("Invalid input.")
        
        elif update_choice == "2":
            new_department = input("Enter the name of the new department: ")
            way_to_search_ = input("How would you like to detect the wanted employee?\n1- ID\n2-Name\n")
            if way_to_search_ == "1":
                try:
                    ID_to_change_department = int(input("Enter the ID: "))
                    change_department(employees, new_department, ID=ID_to_change_department)
                    save()
                except ValueError:
                    print("Invalid input.")
            elif way_to_search_ == "2":
                name_to_change_department = input("Enter the name of the employee: ")
                change_department(employees, new_department, name = name_to_change_department)
                save()
            else:
                print("Invalid choice")
        
        elif update_choice == "3":
            continue
        else:
            print("Invalid choice")

    elif choice == "5":
        way_to_search__ = input("How would you like to detect the wanted employee?\n1- ID\n2-Name\n")
        if way_to_search__ == "1":
            try:
                ID_to_delete = int(input("Enter the ID: "))
                delete_employee(employees, ID = ID_to_delete)
                save()
            except ValueError:
                print("Invalid input.")

        elif way_to_search__ == "2":
            name_to_be_deleted = input("Enter the name of the employee: ")
            delete_employee(employees, name = name_to_be_deleted)
            save()

        else:
            print("Invalid choice")

    elif choice == "6":
        break

    else:
        print("Invalid choice")
