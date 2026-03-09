numbers = []

while True:
    user_input = input("Enter a number (Enter to quit): ")

    if user_input == "":
        break

    numbers.append(float(user_input))

numbers.sort(reverse=True)

print("Top 5 numbers:")
print(numbers[:5])