# Program 27: Second Largest
nums = sorted({int(x) for x in input("Enter numbers separated by spaces: ").split()})
print("Second largest =", nums[-2] if len(nums) > 1 else "not available")
