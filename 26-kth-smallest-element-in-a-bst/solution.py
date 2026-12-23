from typing import List, Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def build(values: List[Optional[int]]) -> Optional[TreeNode]:
    """Build a tree from a level-order list, where None means a missing node."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values):
            if values[i] is not None:
                node.left = TreeNode(values[i])
                queue.append(node.left)
            i += 1
        if i < len(values):
            if values[i] is not None:
                node.right = TreeNode(values[i])
                queue.append(node.right)
            i += 1
    return root


def kth_smallest(root: Optional[TreeNode], k: int) -> int:
    """Return the kth smallest value (1-indexed) in the BST."""
    # TODO: your solution here
    pass


if __name__ == "__main__":
    tests = [
        ([3, 1, 4, None, 2], 1, 1),
        ([5, 3, 6, 2, 4, None, None, 1], 3, 3),
        ([1], 1, 1),
        ([5, 3, 6, 2, 4, None, None, 1], 1, 1),
        ([5, 3, 6, 2, 4, None, None, 1], 6, 6),
        ([2, 1, 3], 2, 2),
    ]

    passed = 0
    for values, k, expected in tests:
        result = kth_smallest(build(values), k)
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"{status}: kth_smallest({values}, k={k}) -> {result} (expected {expected})")

    print(f"\n{passed}/{len(tests)} tests passed")
