# 25 · Validate Binary Search Tree (Medium) · Trees

## The problem
Given the `root` of a binary tree, determine if it is a valid binary search tree (BST).

A valid BST is defined as follows:
- The left subtree of a node contains only nodes with keys **strictly less than** the node's key.
- The right subtree of a node contains only nodes with keys **strictly greater than** the node's key.
- Both the left and right subtrees must also be binary search trees.

Return `True` if the tree is a valid BST, and `False` otherwise. Note that it is not enough to only compare each node with its direct children: every node in the left subtree must be smaller, and every node in the right subtree must be larger.

## Examples
- `root = [2, 1, 3]` returns `True`
- `root = [5, 1, 4, null, null, 3, 6]` returns `False` (the node 3 is in the right subtree of 5, but 3 is less than 5)

Trees are written as level-order lists, where `null` means a missing node.

## Constraints
- The number of nodes in the tree is in the range `[1, 10^4]`.
- `-2^31 <= Node.val <= 2^31 - 1`

## How to run
```bash
python solution.py
```
