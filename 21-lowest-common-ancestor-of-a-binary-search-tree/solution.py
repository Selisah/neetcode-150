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


def find(node: Optional[TreeNode], val: int) -> Optional[TreeNode]:
    """Find and return the node with the given value, or None."""
    if node is None or node.val == val:
        return node
    return find(node.left, val) or find(node.right, val)


def lowest_common_ancestor(root: Optional[TreeNode], p: Optional[TreeNode], q: Optional[TreeNode]) -> Optional[TreeNode]:
    """Return the lowest common ancestor node of p and q in the BST."""
    # TODO: your solution here
    pass


if __name__ == "__main__":
    tests = [
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8, 6),
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4, 2),
        ([2, 1], 2, 1, 2),
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 5, 4),
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 7, 9, 8),
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 0, 5, 2),
    ]

    passed = 0
    for values, p_val, q_val, expected in tests:
        root = build(values)
        result = lowest_common_ancestor(root, find(root, p_val), find(root, q_val))
        result_val = result.val if isinstance(result, TreeNode) else result
        ok = result_val == expected
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"{status}: lowest_common_ancestor({values}, p={p_val}, q={q_val}) -> {result_val} (expected {expected})")

    print(f"\n{passed}/{len(tests)} tests passed")
