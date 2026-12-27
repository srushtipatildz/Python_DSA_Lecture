class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
    #push
    def push(self,value):
        temp=self.top
        new_node=Node(value)
        new_node.next=self.top 
        self.top=new_node
    #display
    def display(self):
        temp=self.top 
        if temp is None:
            print("Empty Stack")
        else:
            while temp is not None:
                print(temp.data)
                temp=temp.next
    #pop
    def pop(self):
        temp=self.top
        if temp is None:
            print("Empty Stack")
        else:
            print("Cancelled Ticket:",temp.data)
            self.top=self.top.next 
    # search
    def search(self,key):
        temp=self.top
        while temp is not None:
            if (key==temp.data):
                print("element found")
                return
            temp=temp.next
    # count 
    def count(self):
        temp=self.top
        count=0
        while temp is not None:
            c=c+1
            temp=temp.next
        print("total data:",c)
s=Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.display()
s.pop()
s.search(20)

