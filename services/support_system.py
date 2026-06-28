from models.employee import Employee
from models.request import Request
import json
from utils.logger import log_event

class ItSupportSystem :
    def __init__(self):
        self.employees = []
        self.requests = []
    def add_employee(self,employee_obj):
        self.employees.append(employee_obj)
        log_event(f"Employee addedd {employee_obj.name}!!")
        print(f"{employee_obj.name} added to the system !")
    def add_request(self,request_obj):
        self.requests.append(request_obj)
        log_event(f"Rquest created of {request_obj.req_id} named {request_obj.name}")
        print(f"Request with request id : {request_obj.req_id} is added to the system!")
    def viewEmployees(self):
        for emp in self.employees:
            print(f" {emp.empId} | {emp.name} | {emp.dept}")
    def viewRequests(self):
       for req in self.requests:
            print(f" {req.req_id} | {req.name} | {req.req_type} | {req.status}")
    def updateRequest(self,req_id,new_status):
        for self in self.requests:
            if self.req_id == req_id:
                self.status = new_status
                print(f"Request {req_id} updated to '{new_status}'")
                return
        print(f"Request {req_id} not found.")
    def save_data(self):
        emp_list = [emp.__dict__ for emp in self.employees]
        req_list = [req.__dict__ for req in self.requests]

        with open("data/employees.json","w") as f:
            json.dump(emp_list,f)
        with open("data/requests.json","w") as f:
            json.dump(req_list,f)
