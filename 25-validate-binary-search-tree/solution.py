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


def is_valid_bst(root: Optional[TreeNode]) -> bool:
    """Return True if the binary tree is a valid binary search tree."""
    # TODO: your solution here
    pass


if __name__ == "__main__":
    tests = [
        ([2, 1, 3], True),
        ([5, 1, 4, None, None, 3, 6], False),
        ([1], True),
        ([2, 2, 2], False),
        ([5, 4, 6, None, None, 3, 7], False),
        ([10, 5, 15, None, None, 6, 20], False),
        ([8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13], True),
    ]

    passed = 0
    for values, expected in tests:
        result = is_valid_bst(build(values))
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"{status}: is_valid_bst({values}) -> {result} (expected {expected})")

    print(f"\n{passed}/{len(tests)} tests passed")
