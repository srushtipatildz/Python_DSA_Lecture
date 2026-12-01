# QUEUE:
# Enqueue: Add element
# Dequeue: Remove element

# front → First element
# rear → Last element

class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Queue:
    def __init__(self):
        self.rear=None
        self.front=None
        # means queue is empty!
# ENQUEUE(add element)(add from rear)
    def enqueue(self,data):
        newnode=Node(data)
        if self.rear is None:
            self.front=self.rear=newnode
        else:
            self.rear.next=newnode
            self.rear=newnode
    def display(self):
        temp=self.front

        while temp is not None:
            print(temp.data)
            temp=temp.next
q1=Queue()
q1.enqueue(10)
q1.enqueue(20)
q1.enqueue(30)
q1.enqueue(40)
q1.display()

