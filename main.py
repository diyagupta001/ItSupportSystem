from services.support_system import ItSupportSystem
from models.employee import Employee
from models.request import Request
from utils.logger import log_event
system = ItSupportSystem()

def menu():
    print("""
    ======== IT Support System ========
    1. Add employee
    2. Add request
    3. View All Employees
    4. View All Requests
    5. Update Request Status
    6. Exit
    """)

while True:
    menu()
    user_input = input("Enter your choice : ").strip()

    try:
        if user_input == "1":
            empId = input("Enter Employee ID : ").strip()
            name = input("Enter Employee name : ").strip()
            dept = input("Enter the Department : ").strip()
            if empId=="" or name =="" or dept=="":
                raise ValueError("Fields cannot be blank")
            emp_obj = Employee(empId,name,dept)
            system.add_employee(emp_obj)

        elif user_input == "2":
            reqId = input("Enter Employee ID : ").strip()
            name = input("Enter Employee name : ").strip()
            req_type = input("Enter Your request : ").strip()
            if reqId=="" or name =="" or req_type=="":
                raise ValueError("Fields cannot be blank")
            req_obj = Request(reqId,name,req_type)
            system.add_request(req_obj)

        elif user_input == "3":
            system.viewEmployees()

        elif user_input == "4":
            system.viewRequests()

        elif user_input == "5":
            req_id = input("Enter Request ID to update : ").strip()
            new_status = input("Enter new status : ").strip()
            if req_id=="" or new_status =="":
                raise ValueError("Fields cannot be blank")
            system.updateRequest(req_id,new_status)

        elif user_input == "6":
            system.save_data()
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")
    except ValueError as e:
        log_event(f"Error : {e}")
        print(f"Invalid input : {e}")


