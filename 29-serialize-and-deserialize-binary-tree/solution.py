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


def same_tree(a: Optional[TreeNode], b: Optional[TreeNode]) -> bool:
    """Return True if two trees have the same structure and values."""
    if a is None and b is None:
        return True
    if a is None or b is None:
        return False
    return a.val == b.val and same_tree(a.left, b.left) and same_tree(a.right, b.right)


class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str:
        """Encode a tree to a single string."""
        # TODO: your solution here
        pass

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Decode your encoded data back to a tree."""
        # TODO: your solution here
        pass


if __name__ == "__main__":
    tests = [
        [1, 2, 3, None, None, 4, 5],
        [],
        [1],
        [1, 2],
        [1, None, 2],
        [-1, 0, 1],
        [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1],
    ]

    codec = Codec()
    passed = 0
    for values in tests:
        original = build(values)
        encoded = codec.serialize(original)
        restored = codec.deserialize(encoded) if isinstance(encoded, str) else None
        ok = isinstance(encoded, str) and same_tree(original, restored)
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"{status}: round trip {values} -> {to_list(restored)} (encoded as {encoded!r})")

    print(f"\n{passed}/{len(tests)} tests passed")
