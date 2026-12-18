# d3 Binary Search Tree: Insert, Delete and Traversals
class Node:
    def __init__(self, data):
        self.data = data
        self.left = self.right = None

def insert(root, x):
    if root is None:
        return Node(x)
    if x < root.data:
        root.left = insert(root.left, x)
    else:
        root.right = insert(root.right, x)
    return root

def delete(root, x):
    if root is None:
        return None
    if x < root.data:
        root.left = delete(root.left, x)
    elif x > root.data:
        root.right = delete(root.right, x)
    else:
        if root.left is None:
            return root.right
        if root.right is None:
            return root.left
        s = root.right  # inorder successor
        while s.left:
            s = s.left
        root.data = s.data
        root.right = delete(root.right, s.data)
    return root

def inorder(r):
    return inorder(r.left) + [r.data] + inorder(r.right) if r else []

def preorder(r):
    return [r.data] + preorder(r.left) + preorder(r.right) if r else []

def postorder(r):
    return postorder(r.left) + postorder(r.right) + [r.data] if r else []

root = None
for x in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, x)
print("Inorder  :", *inorder(root))
print("Preorder :", *preorder(root))
print("Postorder:", *postorder(root))
root = delete(root, 30)
print("After deleting 30:", *inorder(root))
