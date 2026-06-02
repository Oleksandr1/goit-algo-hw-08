"""
Завдання 1. Пошук найменшого значення у двійковому дереві пошуку (BST).

У BST найменший елемент завжди розташований у крайньому лівому вузлі:
рухаємось ліворуч, поки існує лівий нащадок.

Запуск:
    python task_1.py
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


def find_min(root):
    """Повертає найменший ключ у дереві або None, якщо дерево порожнє."""
    if root is None:
        return None
    current = root
    while current.left is not None:
        current = current.left
    return current.key


def main() -> None:
    tree = BinarySearchTree()
    for value in [15, 8, 23, 4, 12, 19, 30, 2]:
        tree.insert(value)

    print("Найменше значення в дереві:", find_min(tree.root))  # 2

    empty = BinarySearchTree()
    print("Найменше значення в порожньому дереві:", find_min(empty.root))  # None


if __name__ == "__main__":
    main()
