from typing import List, Optional


def second_largest(nums: List[int]) -> Optional[int]:
    """
    Return the second-largest distinct number in nums.
    If there is no second distinct value (for example, list too short or all
    equal), return None.
    """
    if not nums or len(nums) < 2:
        return None

    largest = second = None

    for x in nums:
        if largest is None or x > largest:
            # shift largest to second, update largest
            second = largest
            largest = x
        elif x != largest and (second is None or x > second):
            # x is distinct and fits as second largest
            second = x

    return second


# Quick manual tests
if __name__ == "__main__":
    tests = [
        ([3, 1, 2], 2),
        ([5, 5, 5], None),
        ([1], None),
        ([10, 20, 20, 5], 10),
        ([2, 3, 3, 1], 2),
    ]
    for arr, expected in tests:
        print(arr, "->", second_largest(arr), "expected:", expected)

# In this code # We do a single pass tracking largest and second.
# When a new largest is found, the old largest becomes second.
# We ignore duplicates of the largest so the second-largest must be distinct.
# This is O(n) time and O(1) space.
