# 24 · Count Good Nodes in Binary Tree (Medium) · Trees

## The problem
Given a binary tree `root`, a node `X` in the tree is called **good** if, on the path from the root down to `X`, there are no nodes with a value greater than `X`'s value.

Return the number of good nodes in the binary tree. The root is always a good node, since there are no nodes above it.

## Examples
- `root = [3, 1, 4, 3, null, 1, 5]` returns `4` (the good nodes are the root 3, the 4, the 3 under the 1, and the 5)
- `root = [3, 3, null, 4, 2]` returns `3` (the 2 is not good, because the root 3 on its path is greater than it)
- `root = [1]` returns `1`

Trees are written as level-order lists, where `null` means a missing node.

## Constraints
- The number of nodes in the binary tree is in the range `[1, 10^5]`.
- Each node's value is between `[-10^4, 10^4]`.

## How to run
```bash
python solution.py
```
