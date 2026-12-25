# 29 · Serialize and Deserialize Binary Tree (Hard) · Trees

## The problem
Serialization is the process of converting a data structure or object into a sequence of bits so that it can be stored in a file or memory buffer, or transmitted across a network connection link to be reconstructed later in the same or another computer environment.

Design an algorithm to serialize and deserialize a binary tree. There is no restriction on how your serialization/deserialization algorithm should work. You just need to ensure that a binary tree can be serialized to a string, and that this string can be deserialized to the original tree structure.

## Examples
- `root = [1, 2, 3, null, null, 4, 5]` serializes and then deserializes back to `[1, 2, 3, null, null, 4, 5]`
- `root = []` serializes and then deserializes back to `[]`

Trees are written as level-order lists, where `null` means a missing node. Your serialized string does not have to use that format.

## Constraints
- The number of nodes in the tree is in the range `[0, 10^4]`.
- `-1000 <= Node.val <= 1000`

## How to run
```bash
python solution.py
```
