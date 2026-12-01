# supermarket
class Node:
    def __init__(self,p_id,p_name,qnt,price):
        self.p_id=p_id
        self.p_name=p_name
        self.qnt=qnt
        self.price=price
        self.next=None

class LinkedList():
    def __init__(self):
        self.head=None
        # self.head = None means there is no first node. 
        # means linked list is empty
# INSERTION:
    def add_product(self,p_id,p_name,qnt,price):
        new_node=Node(p_id,p_name,qnt,price)

        if self.head is None:
            self.head=new_node
        else:
            temp=self.head #temp is just a temporary variable to traverse!!
            while temp.next is not None: #keep moving until we reach the last node
                temp=temp.next
            temp.next=new_node
# DISPLAY:
    def display(self):
        if self.head is None:
            print("Empty Linked List")
        else:
            temp=self.head

            while temp is not None:
                print("Product ID:", temp.p_id)
                print("Product Name:", temp.p_name)
                print("Quantity:", temp.qnt)
                print("Price:", temp.price)

                temp=temp.next
#SEARCH USING PRODUCT_ID
    def search_product(self):
        search_id=int(input("enter search id"))
        temp=self.head
        while temp is not None:
            if temp.p_id==search_id:
                print("Product Found!")
                print("Name:", temp.p_name)
                print("Quantity:", temp.qnt)
                print("Price:", temp.price)
                return
            temp=temp.next
        print("Product not found!")
#UPDATE PRODUCT QUANTITY:
    def update_quantity(self):
        id=int(input("Enter Product ID:"))
        temp=self.head
        while temp is not None:
            if temp.p_id==id:
                new_qnt=int(input("Enter new quantity"))
                temp.qnt=new_qnt
                print("updated successfully")
                return
            temp=temp.next
        print("Product not found!")
#DELETE PRODUCT THAT IS DISCONTINUED..

# HIGHEST PRICE PRODUCT:
    def highest_price(self):
        
        temp=self.head
        max_node=self.head

        while temp is not None:
            if temp.price>max_node.price:
                max_node=temp
            temp=temp.next 

        print("Max Price Product:",max_node.p_name)

#BELOW A SPECIFIED LIMIT:
    def limit_qnt(self):
        limit=int(input("Enter limit qnt:"))
        temp=self.head
        while temp is not None:
            if temp.qnt<limit:
                print("LESS THAN:",temp.qnt,temp.p_name)
            temp=temp.next

L1=LinkedList()
L1.add_product(1,"Butter",1,100)
L1.add_product(2,"Paneer",4,150)
L1.add_product(3,"masala",6,500)
L1.add_product(4,"tandoori",10,100)

L1.display()
L1.search_product()
L1.update_quantity()
L1.display() #for updated quantity!
L1.highest_price()
L1.limit_qnt()