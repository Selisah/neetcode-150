# 23 · Binary Tree Right Side View (Medium) · Trees

## The problem
Given the `root` of a binary tree, imagine yourself standing on the right side of it. Return the values of the nodes you can see, ordered from top to bottom.

In other words, return the rightmost node at each level of the tree. A node on the left can still be visible if nothing on its level sits further to the right.

## Examples
- `root = [1, 2, 3, null, 5, null, 4]` returns `[1, 3, 4]`
- `root = [1, 2, 3, 4, null, null, null, 5]` returns `[1, 3, 4, 5]`
- `root = [1, null, 3]` returns `[1, 3]`
- `root = []` returns `[]`

Trees are written as level-order lists, where `null` means a missing node.

## Constraints
- The number of nodes in the tree is in the range `[0, 100]`.
- `-100 <= Node.val <= 100`

## How to run
```bash
python solution.py
```
