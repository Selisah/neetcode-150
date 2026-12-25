# 30 · Kth Largest Element in a Stream (Easy) · Heap / Priority Queue

## The problem
Design a class to find the `k`th largest element in a stream. Note that it is the `k`th largest element in sorted order, not the `k`th distinct element.

Implement the `KthLargest` class:
- `KthLargest(int k, int[] nums)` initializes the object with the integer `k` and the stream of integers `nums`.
- `int add(int val)` appends the integer `val` to the stream and returns the element representing the `k`th largest element in the stream.

## Examples
- Start with `k = 3` and `nums = [4, 5, 8, 2]`.
  - `add(3)` returns `4`
  - `add(5)` returns `5`
  - `add(10)` returns `5`
  - `add(9)` returns `8`
  - `add(4)` returns `8`

## Constraints
- `1 <= k <= 10^4`
- `0 <= nums.length <= 10^4`
- `-10^4 <= nums[i] <= 10^4`
- `-10^4 <= val <= 10^4`
- At most `10^4` calls will be made to `add`.
- It is guaranteed that there will be at least `k` elements in the stream when you search for the `k`th element.

## How to run
```bash
python solution.py
```
