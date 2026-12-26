class BSTNode:
    def __init__(self, key, value):
        self.key, self.value = key, value
        self.left = self.right = None

class BinarySearchTree:
    """BST keyed by integer timestamp."""
    def __init__(self):
        self.root = None

    def insert(self, key, value):
        def _insert(node):
            if node is None:
                return BSTNode(key, value)
            if key < node.key:
                node.left = _insert(node.left)
            elif key > node.key:
                node.right = _insert(node.right)
            else:
                node.value = value
            return node
        self.root = _insert(self.root)

    def search(self, key):
        node = self.root
        while node:
            if key == node.key:
                return node.value
            node = node.left if key < node.key else node.right
        return None

    def inorder(self):
        result = []
        def walk(node):
            if node:
                walk(node.left)
                result.append((node.key, node.value))
                walk(node.right)
        walk(self.root)
        return result
