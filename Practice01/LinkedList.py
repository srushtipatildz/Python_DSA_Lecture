class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None

    def insert_beg(self,value):
        new_node=Node(value)
        new_node.next=self.head
        self.head=new_node

    def display(self):
        temp=self.head
        while temp is not None:
            print(temp.data,end="->")
            temp=temp.next
        print("None")
    def insert_end(self,value):
        new_node=Node(value)
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new_node 
    def delete_first(self):
        if self.head is None:
            print("Empty")
        else:
            self.head=self.head.next

    def search(self,value):
        temp=self.head
        while temp is not None:
            if temp.data==value:
                print("Element Found")
                return
            temp=temp.next
        print("element not found!")
L1=LinkedList()
L1.insert_beg(90)
L1.insert_beg(80)
L1.insert_beg(34)
L1.insert_beg(30)
L1.insert_end(100)
L1.delete_first()
L1.search(90)
L1.display()
