# Program 17: Gcd And Lcm
a = int(input("First number: "))
b = int(input("Second number: "))
x, y = a, b
while y:
    x, y = y, x % y
print("GCD =", x)
print("LCM =", a * b // x)
