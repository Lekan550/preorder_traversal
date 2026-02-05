# Tree Node class
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# 1. Recursive Preorder Traversal
def preorder_recursive(root):
    result = []

    def traverse(node):
        if not node:
            return

        result.append(node.val)  # Visit root
        traverse(node.left)  # Traverse left subtree
        traverse(node.right)  # Traverse right subtree

    traverse(root)
    return result


# 2. Iterative Preorder Traversal (using stack)
def preorder_iterative(root):
    if not root:
        return []

    result = []
    stack = [root]

    while stack:
        node = stack.pop()
        result.append(node.val)

        # Push right first, then left (so left is processed first)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

    return result


# 3. Simple recursive version (prints directly)
def preorder_print(root):
    if root:
        print(root.val, end=' ')  # Visit root
        preorder_print(root.left)  # Traverse left
        preorder_print(root.right)  # Traverse right


# 4. Preorder with level tracking
def preorder_with_level(root, level=0):
    if not root:
        return

    print(f"{'  ' * level}Level {level}: {root.val}")
    preorder_with_level(root.left, level + 1)
    preorder_with_level(root.right, level + 1)


# Create a sample binary tree
#        1
#       / \
#      2   3
#     / \   \
#    4   5   6
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.right = TreeNode(6)

# Test all implementations
print("=== Preorder Traversal Examples ===\n")

print("1. Recursive Preorder:")
print(preorder_recursive(root))

print("\n2. Iterative Preorder:")
print(preorder_iterative(root))

print("\n3. Preorder Print:")
preorder_print(root)

print("\n\n4. Preorder with Levels:")
preorder_with_level(root)

# Example 2: Different tree
print("\n\n=== Example 2: Different Tree ===")
#        10
#       /  \
#      5    15
#     / \   / \
#    3   7 12  20
root2 = TreeNode(10)
root2.left = TreeNode(5)
root2.right = TreeNode(15)
root2.left.left = TreeNode(3)
root2.left.right = TreeNode(7)
root2.right.left = TreeNode(12)
root2.right.right = TreeNode(20)

print("Preorder:", preorder_recursive(root2))

# Example 3: Single node
print("\n=== Example 3: Single Node ===")
root3 = TreeNode(42)
print("Preorder:", preorder_recursive(root3))

# Example 4: Empty tree
print("\n=== Example 4: Empty Tree ===")
root4 = None
print("Preorder:", preorder_recursive(root4))

# Comparison of all three traversals
print("\n\n=== Comparison: Preorder, Inorder, Postorder ===")


def inorder(root):
    result = []

    def traverse(node):
        if not node:
            return
        traverse(node.left)
        result.append(node.val)
        traverse(node.right)

    traverse(root)
    return result


def postorder(root):
    result = []

    def traverse(node):
        if not node:
            return
        traverse(node.left)
        traverse(node.right)
        result.append(node.val)

    traverse(root)
    return result


print(f"Tree structure:")
print("       1")
print("      / \\")
print("     2   3")
print("    / \\   \\")
print("   4   5   6")
print()
print(f"Preorder:  {preorder_recursive(root)}  (Root -> Left -> Right)")
print(f"Inorder:   {inorder(root)}  (Left -> Root -> Right)")
print(f"Postorder: {postorder(root)}  (Left -> Right -> Root)")