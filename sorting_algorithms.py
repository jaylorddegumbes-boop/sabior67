full_name = "Jay Lord Degumbes"

# 1. Build the unsorted array: exclude spaces/symbols and discard duplicate letters
unsorted_array = []
seen_letters = set()

for char in full_name.lower():
    if char.isalpha() and char not in seen_letters:
        seen_letters.add(char)
        unsorted_array.append(char)

# 2. Copy into sorted_array and sort alphabetically (A-Z) using Bubble Sort
sorted_array = unsorted_array.copy()
n = len(sorted_array)

for i in range(n - 1):
    for j in range(n - 1 - i):
        if sorted_array[j] > sorted_array[j + 1]:
            sorted_array[j], sorted_array[j + 1] = sorted_array[j + 1], sorted_array[j]

# 3. Display both arrays
print("Full Name:", full_name)
print("Unsorted Array:", unsorted_array)
print("Sorted Array:  ", sorted_array)