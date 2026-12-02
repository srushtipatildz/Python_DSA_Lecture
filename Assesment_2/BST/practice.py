class Node():
    def __init__(self,data):
        self.data=data
        self.right=None
        self.left=None
class BST():
    def __init__(self):
        self.root=None
# INSERT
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
# INORDER(ASC)
    def inorder(self,root):
        if root is not None:
            self.inorder(root.left)
            print(root.data," ")
            self.inorder(root.right)
    def minimum(self):
        temp=self.root
        while temp.left is not None:
            temp=temp.left
        print(temp.data)

    def max(self):
        temp=self.root
        while temp.right is not None:
            temp=temp.right
        print(temp.data)


b=BST()
b.add(10)
b.add(90)
b.add(50)
b.inorder(b.root)
b.minimum()
b.max()