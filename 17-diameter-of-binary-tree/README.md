# 17 · Diameter of Binary Tree (Easy) · Trees

## The problem
Given the `root` of a binary tree, return the length of the diameter of the tree.

The diameter of a binary tree is the length of the longest path between any two nodes in the tree. This path may or may not pass through the root.

The length of a path between two nodes is the number of edges between them.

## Examples
- `root = [1, 2, 3, 4, 5]` returns `3` (the longest path is `[4, 2, 1, 3]` or `[5, 2, 1, 3]`)
- `root = [1, 2]` returns `1`
- `root = [1]` returns `0`

Trees are written as level-order lists, where `null` means a missing node.

## Constraints
- The number of nodes in the tree is in the range `[1, 10^4]`.
- `-100 <= Node.val <= 100`

## How to run
```bash
python solution.py
```
