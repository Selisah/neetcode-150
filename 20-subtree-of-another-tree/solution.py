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


def is_subtree(root: Optional[TreeNode], sub_root: Optional[TreeNode]) -> bool:
    """Return True if sub_root is a subtree of root, otherwise False."""
    # TODO: your solution here
    pass


if __name__ == "__main__":
    tests = [
        ([3, 4, 5, 1, 2], [4, 1, 2], True),
        ([3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2], False),
        ([1, 1], [1], True),
        ([1, 2, 3], [1, 2, 3], True),
        ([3, 4, 5, 1, None, None, 2], [3, 1, 2], False),
        ([1], [1], True),
    ]

    passed = 0
    for root_values, sub_values, expected in tests:
        result = is_subtree(build(root_values), build(sub_values))
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"{status}: is_subtree({root_values}, {sub_values}) -> {result} (expected {expected})")

    print(f"\n{passed}/{len(tests)} tests passed")
