# supermarket:
class Node:
    def __init__(self,pid,pname,qnt,price):
        self.pid=pid
        self.pname=pname
        self.qnt=qnt
        self.price=price
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None
# Q1.add product:
    def add_product(self,pid,pname,qnt,price):
        new_node=Node(pid,pname,qnt,price)

        if self.head is None:
            self.head=new_node
        else:
            temp=self.head

            while temp.next is not None:
                temp=temp.next
            temp.next=new_node 
# traverse:
    def display(self):
        temp=self.head

        if temp is None:
            print("No products avilable")
        else:
            while temp is not None:
                 print("Product ID:", temp.pid)
                 print("Product Name:", temp.pname)
                 print("Quantity:", temp.qnt)
                 print("Price:", temp.price)
                 print("-------------------")

                 temp=temp.next
# max price:
    def max_price(self):
        if self.head is None:
            print("Empty")
        temp=self.head
        max_product=temp
        

l1=LinkedList()
l1.add_product(100,"Book",1,1000)
l1.add_product(101,"pen",2,100)
l1.add_product(102,"pencil",3,50)
l1.add_product(103,"sharpner",5,20)
l1.display()