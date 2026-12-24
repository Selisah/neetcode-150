# 28 · Binary Tree Maximum Path Sum (Hard) · Trees

## The problem
A path in a binary tree is a sequence of nodes where each pair of adjacent nodes in the sequence has an edge connecting them. A node can only appear in the sequence at most once. Note that the path does not need to pass through the root.

The path sum of a path is the sum of the node's values in the path.

Given the `root` of a binary tree, return the maximum path sum of any non-empty path.

## Examples
- `root = [1, 2, 3]` returns `6` (the path `2 -> 1 -> 3` has sum `2 + 1 + 3 = 6`)
- `root = [-10, 9, 20, null, null, 15, 7]` returns `42` (the path `15 -> 20 -> 7` has sum `15 + 20 + 7 = 42`)

Trees are written as level-order lists, where `null` means a missing node.

## Constraints
- The number of nodes in the tree is in the range `[1, 3 * 10^4]`.
- `-1000 <= Node.val <= 1000`

## How to run
```bash
python solution.py
```
