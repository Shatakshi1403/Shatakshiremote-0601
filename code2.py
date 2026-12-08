def main():
    a, b = 10, 20
    print("Before:", a, b)

    # 1. Tuple unpacking (the Pythonic way)
    a, b = b, a
    print("Tuple swap:", a, b)

    # 2. Using a temp variable (classic)
    temp = a
    a = b
    b = temp
    print("Temp swap:", a, b)

    # 3. Arithmetic (no extra variable, integers only)
    a = a + b
    b = a - b
    a = a - b
    print("Arithmetic swap:", a, b)

    # 4. XOR (no extra variable, integers only)
    a = a ^ b
    b = a ^ b
    a = a ^ b
    print("XOR swap:", a, b)

    # 5. Swapping list elements
    nums = [1, 2, 3, 4, 5]
    nums[0], nums[-1] = nums[-1], nums[0]
    print("List swap:", nums)


if __name__ == "__main__":
    main()