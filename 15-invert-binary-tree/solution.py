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


def to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    """Turn a tree back into a level-order list (trailing Nones removed)."""
    if root is None:
        return []
    out: List[Optional[int]] = []
    queue: List[Optional[TreeNode]] = [root]
    while queue:
        node = queue.pop(0)
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """Invert the binary tree and return its root."""
    # TODO: your solution here
    pass


if __name__ == "__main__":
    tests = [
        ([1, 2, 3, 4, 5, 6, 7], [1, 3, 2, 7, 6, 5, 4]),
        ([3, 2, 1], [3, 1, 2]),
        ([], []),
        ([1], [1]),
        ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
        ([1, 2, None, 3], [1, None, 2, None, 3]),
    ]

    passed = 0
    for values, expected in tests:
        result = to_list(invert_tree(build(values)))
        ok = result == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"{status}: invert_tree({values}) -> {result} (expected {expected})")

    print(f"\n{passed}/{len(tests)} tests passed")
