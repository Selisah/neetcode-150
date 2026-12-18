# 19 · Same Tree (Easy) · Trees

## The problem
Given the roots of two binary trees `p` and `q`, write a function to check if they are the same or not.

Two binary trees are considered the same if they are structurally identical, and the nodes have the same value.

## Examples
- `p = [1, 2, 3]`, `q = [1, 2, 3]` returns `true`
- `p = [1, 2]`, `q = [1, null, 2]` returns `false`
- `p = [1, 2, 1]`, `q = [1, 1, 2]` returns `false`

Trees are written as level-order lists, where `null` means a missing node.

## Constraints
- The number of nodes in both trees is in the range `[0, 100]`.
- `-10^4 <= Node.val <= 10^4`

## How to run
```bash
python solution.py
```
