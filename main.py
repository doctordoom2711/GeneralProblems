arr = list(map(int, input("Enter elements: ").split()))

if len(arr) < 2:
    print("Please enter at least 2 elements.")
    exit()

arr.sort()
n = len(arr)

if arr[0] * arr[1] > arr[n-2] * arr[n-1]:
    a, b = arr[0], arr[1]
else:
    a, b = arr[n-2], arr[n-1]

print(f"Pair: ({a}, {b}), Product: {a * b}")