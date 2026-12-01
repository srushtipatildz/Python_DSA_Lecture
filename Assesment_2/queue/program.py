class Node():
    def __init__(self,p_id,p_name,priority):
        self.p_id=p_id
        self.p_name=p_name
        self.priority=priority
        self.next=None
class Queue():
    def __init__(self):
        self.rear=None
        self.front=None