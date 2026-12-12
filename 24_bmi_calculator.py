# Program 24: Bmi Calculator
w = float(input("Weight (kg): "))
h = float(input("Height (m): "))
bmi = w / h ** 2
if bmi < 18.5:
    cat = "Underweight"
elif bmi < 25:
    cat = "Normal"
elif bmi < 30:
    cat = "Overweight"
else:
    cat = "Obese"
print(f"BMI = {bmi:.1f} ({cat})")
