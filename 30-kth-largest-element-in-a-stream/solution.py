from typing import List, Optional


class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        """Initialize with k and the starting stream of integers."""
        # TODO: your solution here
        pass

    def add(self, val: int) -> int:
        """Append val to the stream and return the kth largest element."""
        # TODO: your solution here
        pass


if __name__ == "__main__":
    tests = [
        (3, [4, 5, 8, 2], [3, 5, 10, 9, 4], [4, 5, 5, 8, 8]),
        (1, [], [-3, -2, -4, 0, 4], [-3, -2, -2, 0, 4]),
        (2, [0], [-1, 1, -2, -4, 3], [-1, 0, 0, 0, 1]),
        (3, [1, 2, 3, 3], [3, 5, 6, 7, 8], [3, 3, 5, 6, 7]),
    ]

    passed = 0
    total = 0
    for k, nums, adds, expected in tests:
        stream = KthLargest(k, nums)
        results = [stream.add(val) for val in adds]
        ok = results == expected
        total += 1
        passed += ok
        status = "PASS" if ok else "FAIL"
        print(f"{status}: KthLargest({k}, {nums}) then add {adds} -> {results} (expected {expected})")

    print(f"\n{passed}/{total} tests passed")
