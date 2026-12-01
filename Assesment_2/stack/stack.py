class Node:
    def __init__(self,ticket_id):
        self.ticket_id=ticket_id 
        self.next=None
class stack:
    def __init__(self):
        self.top=None
        # top is none rn because stack is empty!
#PUSH
    def push(self,ticket_id):
        newnode=Node(ticket_id)
        newnode.next=self.top #IMP LINE 01
        self.top=newnode #IMP LINE 02

        print("Ticket Booked",ticket_id)
#DISPLAY:
    def display(self):
        temp=self.top
        if temp is None:
            print("Stack is empty!")
        else:
            while temp is not None:
                print(temp.ticket_id)
                temp=temp.next
#POP:
    def pop(self):
        temp=self.top
        if temp is None:
            print("Empty")
        else:
            print("Cancelled ticket:",temp.ticket_id)
            self.top=self.top.next
# SEARCH
    def search(self,key):
        temp=self.top
        while temp is not None:
            if temp.ticket_id==key:
                print("Ticket Found",key)
                return
            temp=temp.next
#COUNT:
    def count(self):
        temp=self.top
        c=0
        while temp is not None:
            c=c+1
            temp=temp.next
        print("Total Tickets:",c)
s=stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
print("All Booked tickets!")
s.display()
s.pop()
s.search(30)
s.count()
