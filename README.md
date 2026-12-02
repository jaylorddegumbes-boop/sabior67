# Assessment 3.7: Sorting Algorithms

## Algorithm: Building and Sorting Unique Letters Using Bubble Sort

1. **Input Full Name:** Store the full name `"Jay Lord Degumbes"`.
2. **Initialize Data Structures:** Create an empty list `unsorted_array` to hold unique letters and an empty set `seen_letters` to track letters already encountered.
3. **Filter and Deduplicate Characters:** Convert the full name to lowercase and iterate through each character `char`:
   - Check if `char` is an alphabetic letter (`A–Z` / `a–z`) and is not already in `seen_letters`.
   - If true, add `char` to `seen_letters` and append `char` to `unsorted_array`.
   - Otherwise, skip it (excluding spaces, symbols, and duplicate letters).
   - **Resulting `unsorted_array`:** `['j', 'a', 'y', 'l', 'o', 'r', 'd', 'e', 'g', 'u', 'm', 'b']`
4. **Copy to Sorted Array:** Create `sorted_array` as a copy of `unsorted_array` so the original unsorted array remains unchanged, and set `n` to the length of `sorted_array`.
5. **Sort Using Bubble Sort (Ascending / A–Z):**
   - Repeat outer pass `i` from `0` to `n - 2`:
     - Compare adjacent elements from index `j = 0` to `n - 2 - i`:
       - If `sorted_array[j] > sorted_array[j + 1]`, swap `sorted_array[j]` and `sorted_array[j + 1]`.
   - **Resulting `sorted_array`:** `['a', 'b', 'd', 'e', 'g', 'j', 'l', 'm', 'o', 'r', 'u', 'y']`
6. **Output Results:** Print the full name, `unsorted_array`, and `sorted_array`.