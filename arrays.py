from typing import List


def find_two_sum(nums: List[int], target: int) -> List[int]:
    for i, num in enumerate(nums):
        number_to_find = target - num
        for j in range(i + 1, len(nums)):
            if nums[j] == number_to_find:
                return [i, j]
    return None


def find_two_sum(nums: List[int], target: int) -> List[int]:
    seen = {}
    for i, num in enumerate(nums):
        if target - num in seen:
            return [seen[target - num], i]
        seen[num] = i
    return None


print(find_two_sum([1, 3, 7, 9, 2], 11))
print(find_two_sum([1, 3, 7, 9, 2], 25))
print(find_two_sum([5], 5))
print(find_two_sum([11, 12], 23))
