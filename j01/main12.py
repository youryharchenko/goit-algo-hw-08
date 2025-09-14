class Node:

    def __init__(self, key) -> None:
        self.key = key
        self.left: Node | None  = None
        self.right: Node | None  = None
        self.height: int = 1

class AVLTree:
    def __init__(self):
        self.root: Node | None = None

    def get_height(self, node: Node | None) -> int:
        if node:
            return node.height
        return 0
    
    def get_balance(self, node: Node | None) -> int:
        if node:
            return self.get_height(node.left) - self.get_height(node.right)
        return 0
    
    def right_rotate(self, y: Node) -> Node | None:
        x = y.left
        if x:
            t2 = x.right
            x.right = y
            y.left = t2
            y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
            x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        return x
    
    def left_rotate(self, x: Node) -> Node | None:
        y = x.right
        if y:
            t2 = y.left
            y.left = x
            x.right = t2
            x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
            y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        return y

    def insert(self, node: Node | None, key):
        if not node:
            return Node(key)

        if key < node.key:
            node.left = self.insert(node.left, key)
        elif key > node.key:
            node.right = self.insert(node.right, key)

        # Update the balance factor and balance the tree
        node.height = 1 + max(self.get_height(node.left), self.get_height(node.right))
        balance = self.get_balance(node)

        # Balancing the tree

        # Left Left
        if balance > 1 and self.get_balance(node.left) >= 0:
            return self.right_rotate(node)

        # Left Right
        if balance > 1 and self.get_balance(node.left) < 0:
            if node.left:
                node.left = self.left_rotate(node.left)
            return self.right_rotate(node)

        # Right Right
        if balance < -1 and self.get_balance(node.right) <= 0:
            return self.left_rotate(node)

        # Right Left
        if balance < -1 and self.get_balance(node.right) > 0:
            if node.right:
                node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node
    
    def in_order_traversal(self, node: Node | None, ordered: list):
         if node:
            self.in_order_traversal(node.left, ordered)
            ordered.append(node.key)
            self.in_order_traversal(node.right, ordered)

    
    # Task1 - find minimum
    def find_min(self, node: Node | None) -> Node | None:
        if node:
            while node.left:
                node = node.left 
            return node
        return None
    
    # Task2 - calc sum
    def sum(self, node: Node | None, s):
        if node:
            s = self.sum(node.left, s)
            s += node.key
            s = self.sum(node.right, s)
        return s
            

def main():
    letters = ['C', 'B', 'E', 'A', 'D', 'H', 'G', 'F']
    avl_letters = AVLTree()
    root_letters = None

    for letter in letters:
        root_letters = avl_letters.insert(root_letters, letter)

    ordered = []
    avl_letters.in_order_traversal(root_letters, ordered)
    print("Source")
    print(letters)
    print("Ordered")
    print(ordered)

    print("\n*** Task 1 ***\n")
    print("Minimum")
    min_node = avl_letters.find_min(root_letters)
    if min_node:
        print(min_node.key)
    else:
        print(min_node)

    print("\n*** Task 2 ***\n")
    print("Concat")
    print(avl_letters.sum(root_letters, ""))

    avl_numbers = AVLTree()
    root_numbers = None
    for n in range(101):
        root_numbers = avl_numbers.insert(root_numbers, n)

    print("Sum 0-100") 
    print(f"{avl_numbers.sum(root_numbers, 0)} == {sum(range(101))}")   
    


    

