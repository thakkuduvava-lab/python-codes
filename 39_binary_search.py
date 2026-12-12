# Program 39: Binary Search
nums = sorted(int(x) for x in input("Enter numbers separated by spaces: ").split())
target = int(input("Number to find: "))
lo, hi = 0, len(nums) - 1
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] == target:
        print("Found at index", mid, "in the sorted list", nums)
        break
    elif nums[mid] < target:
        lo = mid + 1
    else:
        hi = mid - 1
else:
    print("Not found")
