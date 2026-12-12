# Program 38: Linear Search
nums = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
target = int(input("Number to find: "))
for i, v in enumerate(nums):
    if v == target:
        print("Found at index", i)
        break
else:
    print("Not found")
