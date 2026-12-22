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


def right_side_view(root: Optional[TreeNode]) -> List[int]:
    """Return the values of the nodes visible from the right side, top to bottom."""
    # TODO: your solution here
    pass


if __name__ == "__main__":
    tests = [
        ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
        ([1, 2, 3, 4, None, None, None, 5], [1, 3, 4, 5]),
        ([1, None, 3], [1, 3]),
        ([], []),
        ([1], [1]),
        ([1, 2, None, 3, None, 4], [1, 2, 3, 4]),
        ([1, 2, 3, None, 4], [1, 3, 4]),
    ]

    passed = 0
    for values, expected in tests:
        result = right_side_view(build(values))
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"{status}: right_side_view({values}) -> {result} (expected {expected})")

    print(f"\n{passed}/{len(tests)} tests passed")
