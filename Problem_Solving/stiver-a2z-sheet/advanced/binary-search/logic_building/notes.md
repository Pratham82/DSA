# Floor and Ceil in Sorted Array

**Problem**: In a sorted array, find the floor of `x` (largest element `<= x`) and the ceil (smallest element `>= x`). Output `-1` for either one if it doesn't exist.

**Pattern**: Binary search, "save the candidate and keep searching" (the same idea as lower bound and search insert position).

**Approach**
- Brute force first: scan once and track the best floor and best ceil. O(n).
- Run two separate binary searches, one for floor and one for ceil. Start each answer at `-1`.
- Floor: if `nums[mid] <= x`, it is valid. Save it and set `low = mid + 1`, because only the right side can hold a bigger valid value. Otherwise set `high = mid - 1`.
- Ceil: if `nums[mid] >= x`, it is valid. Save it and set `high = mid - 1`, because only the left side can hold a smaller valid value. Otherwise set `low = mid + 1`.
- `low` and `high` are indices. The answer variables hold values. Reset `low, high` before the second search.

![floor and ceil walkthrough for x = 5](floor_and_ceil.gif)

**Complexity**: Time O(log n), space O(1). Brute force is O(n) time.

**Pitfalls**
- `new Solution()` is not Python. Use `Solution()`.
- `range(nums)` needs an int. Use `range(len(nums))` or loop over the values.
- Don't name variables `min` or `max`. They shadow the built-ins.
- Starting `ceil = -1` in the brute force means `i < ceil` is never true. Use `math.inf` and convert back to `-1` at the end.
- `ceil = max(nums)` gives the wrong answer when `x` is larger than every element (it should be `-1`).
- Don't assign values to `low` or `high`. They move with `mid + 1` or `mid - 1`.
- The loop condition is `low <= high`. With `low < high` the last element is skipped.
- Test `x` below all elements, `x` above all elements, `x` present, and duplicates.
