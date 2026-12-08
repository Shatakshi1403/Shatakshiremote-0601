def reverse_list(lst):
    """Two-pointer, in-place reversal. O(n) time, O(1) space."""
    left, right = 0, len(lst) - 1
    while left < right:
        lst[left], lst[right] = lst[right], lst[left]
        left += 1
        right -= 1
    return lst


def main():
    nums = [1, 2, 3, 4, 5,6,7]
    print("Original:", nums)

    # 1. Manual two-pointer (in place)
    print("Two-pointer:", reverse_list(nums.copy()))

    # 2. Built-in reverse() -> in place, returns None
    a = nums.copy()
    a.reverse()
    print("reverse():", a)

    # 3. Slicing -> creates a new list
    print("Slicing [::-1]:", nums[::-1])

    # 4. reversed() -> returns an iterator
    print("reversed():", list(reversed(nums)))


if __name__ == "__main__":
    main()