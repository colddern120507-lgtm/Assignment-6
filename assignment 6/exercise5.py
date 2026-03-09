def remove_odd(numbers):
    result = []

    for num in numbers:
        if num % 2 == 0:
            result.append(num)

    return result


def main():
    numbers = [1, 3, 6, 7, 8, 9, 10, 11]

    new_list = remove_odd(numbers)

    print("Original list:", numbers)
    print("Without odd numbers:", new_list)


main()