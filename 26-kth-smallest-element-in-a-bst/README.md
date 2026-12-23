# 26 · Kth Smallest Element in a BST (Medium) · Trees

## The problem
Given the `root` of a binary search tree, and an integer `k`, return the `k`th smallest value (**1-indexed**) of all the values of the nodes in the tree.

Because the tree is a BST, the values in order from smallest to largest follow a predictable pattern, but you don't have to use any particular approach.

## Examples
- `root = [3, 1, 4, null, 2]`, `k = 1` returns `1`
- `root = [5, 3, 6, 2, 4, null, null, 1]`, `k = 3` returns `3`

Trees are written as level-order lists, where `null` means a missing node.

## Constraints
- The number of nodes in the tree is `n`.
- `1 <= k <= n <= 10^4`
- `0 <= Node.val <= 10^4`

## How to run
```bash
python solution.py
```
