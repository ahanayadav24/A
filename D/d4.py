# d4 AVL Tree Insertion and Rotations
class Node:
    def __init__(self, data):
        self.data, self.left, self.right, self.h = data, None, None, 1

def height(n):
    return n.h if n else 0

def update(n):
    n.h = 1 + max(height(n.left), height(n.right))
    return n

def rotate_right(y):
    x = y.left
    y.left, x.right = x.right, y
    update(y)
    return update(x)

def rotate_left(x):
    y = x.right
    x.right, y.left = y.left, x
    update(x)
    return update(y)

def insert(n, x):
    if n is None:
        return Node(x)
    if x < n.data:
        n.left = insert(n.left, x)
    elif x > n.data:
        n.right = insert(n.right, x)
    else:
        return n
    update(n)
    b = height(n.left) - height(n.right)  # balance factor
    if b > 1 and x < n.left.data:  # LL
        return rotate_right(n)
    if b < -1 and x > n.right.data:  # RR
        return rotate_left(n)
    if b > 1:  # LR
        n.left = rotate_left(n.left)
        return rotate_right(n)
    if b < -1:  # RL
        n.right = rotate_right(n.right)
        return rotate_left(n)
    return n

def inorder(n):
    return inorder(n.left) + [n.data] + inorder(n.right) if n else []

def preorder(n):
    return [n.data] + preorder(n.left) + preorder(n.right) if n else []

root = None
for x in [10, 20, 30, 40, 50, 25]:
    root = insert(root, x)
print("Root    :", root.data)
print("Inorder :", *inorder(root))
print("Preorder:", *preorder(root))
