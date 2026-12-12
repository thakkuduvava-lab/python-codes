# Program 25: Sort A List
nums = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
print("Ascending :", sorted(nums))
print("Descending:", sorted(nums, reverse=True))
