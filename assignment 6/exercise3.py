names = set()

while True:
    name = input("Enter name (Enter to quit): ")

    if name == "":
        break

    if name in names:
        print("Existing name")
    else:
        print("New name")
        names.add(name)

print("\nAll names:")
for n in names:
    print(n)