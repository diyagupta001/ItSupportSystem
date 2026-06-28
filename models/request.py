class Request :
    def __init__(self,req_id,name,req_type):
        self.req_id = req_id
        self.name = name
        self.req_type = req_type
        self.status = "Pending"

