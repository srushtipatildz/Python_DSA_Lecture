class Node(): 
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None
        # initially both empty because node has no children
        
class BST():
    def __init__(self):
        self.root=None
        # node is empty

        # insertion:
    def insert(self,root,data):
        if root is None:
            return Node(data)

        if data<root.data: 
            root.left=self.insert(root.left,data)

        elif data>root.data:
            root.right=self.insert(root.right,data)

        return root 
    def add(self,data):
            self.root=self.insert(self.root,data)
# INORDER(ASCENDING):LEFT--ROOT-RIGHT
    def inorder(self,root):
        if root is not None:
            self.inorder(root.left)
            print(root.data," ")
            self.inorder(root.right)
# MINIMUM
    def minimum(self):
        temp=self.root
        while temp.left is not None:
            temp=temp.left
        print("Minimum:",temp.data)
# MAXIMUM
    def maximum(self):
        temp=self.root
        while temp.right is not None:
            temp=temp.right
        print("Maximum:",temp.data)
# SEARCH:
    def search(self,root,key):
        if root is None:
            print("Not found")
        if root.data==key:
            print("Value found:",root.data)
        elif key<root.data:
            self.search(root.left,key)
        else:
            self.search(root.right,key)
#PREORDER-->ROOT-LEFT-RIGHT
    def preorder(self,root):
        if root is None:
            return 
        print(root.data," ")
        self.preorder(root.left)
        self.preorder(root.right)

#POSTORDER--> LEFT-RIGHT-ROOT
    def postorder(self,root):
        if root is None:
            return
        self.postorder(root.left)
        self.postorder(root.right)
        print(root.data,end=" ")

b=BST()
b.add(50)
b.add(90)
b.add(30) 
b.add(40)
b.add(100)
b.inorder(b.root)
b.minimum()
b.maximum()
b.search(b.root,100)
print("Preorder:")
b.preorder(b.root)
b.postorder(b.root)
