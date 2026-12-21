# 21 · Lowest Common Ancestor of a Binary Search Tree (Medium) · Trees

## The problem
Given a binary search tree (BST), find the lowest common ancestor (LCA) node of two given nodes `p` and `q` in the BST, and return that node's value.

The lowest common ancestor is defined between two nodes `p` and `q` as the lowest node in the tree that has both `p` and `q` as descendants (where we allow a node to be a descendant of itself).

In a BST, every node's left subtree holds only smaller values, and its right subtree holds only larger values.

## Examples
- `root = [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5]`, `p = 2`, `q = 8` returns `6` (the LCA of nodes 2 and 8 is 6)
- `root = [6, 2, 8, 0, 4, 7, 9, null, null, 3, 5]`, `p = 2`, `q = 4` returns `2` (the LCA of nodes 2 and 4 is 2, since a node can be a descendant of itself)
- `root = [2, 1]`, `p = 2`, `q = 1` returns `2`

Trees are written as level-order lists, where `null` means a missing node. `p` and `q` are given as node values.

## Constraints
- The number of nodes in the tree is in the range `[2, 10^5]`.
- `-10^9 <= Node.val <= 10^9`
- All `Node.val` are unique.
- `p != q`
- `p` and `q` will exist in the BST.

## How to run
```bash
python solution.py
```
