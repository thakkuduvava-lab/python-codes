# Program 16: Leap Year
y = int(input("Enter a year: "))
leap = (y % 4 == 0 and y % 100 != 0) or y % 400 == 0
print(y, "is a leap year" if leap else "is not a leap year")
