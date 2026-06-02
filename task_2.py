"""
Завдання 2. Сума всіх значень у двійковому дереві пошуку (BST).

Рекурсивно обходимо дерево: сума = ключ вузла + сума лівого піддерева
+ сума правого піддерева.

Запуск:
    python task_2.py
"""


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key) -> None:
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node


def tree_sum(root) -> int:
    """Повертає суму всіх ключів у дереві (0 для порожнього дерева)."""
    if root is None:
        return 0
    return root.key + tree_sum(root.left) + tree_sum(root.right)


def main() -> None:
    tree = BinarySearchTree()
    values = [15, 8, 23, 4, 12, 19, 30, 2]
    for value in values:
        tree.insert(value)

    print("Сума всіх значень у дереві:", tree_sum(tree.root))  # 113
    print("Перевірка (sum списку):", sum(values))

    empty = BinarySearchTree()
    print("Сума в порожньому дереві:", tree_sum(empty.root))  # 0


if __name__ == "__main__":
    main()
