# Demonstrating ambiguity in grammar
# Grammar:
# E -> E + E
# E -> E * E
# E -> id

class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def print_tree(node, level=0):
    if node is not None:
        print_tree(node.right, level + 1)
        print("   " * level + node.value)
        print_tree(node.left, level + 1)


def parse1():
    # Parse tree for: id + (id * id)
    tree = Node("+",
                Node("id"),
                Node("*",
                     Node("id"),
                     Node("id")))
    return tree


def parse2():
    # Parse tree for: (id + id) * id
    tree = Node("*",
                Node("+",
                     Node("id"),
                     Node("id")),
                Node("id"))
    return tree


print("Input string: id + id * id\n")

print("Parse Tree 1: id + (id * id)\n")
t1 = parse1()
print_tree(t1)

print("\n\nParse Tree 2: (id + id) * id\n")
t2 = parse2()
print_tree(t2)

print("\nConclusion: The grammar is ambiguous because the same string produces two different parse trees.")
