import math

print("Trigonometric Calculator")
print("1. Sin")
print("2. Cos")
print("3. Tan")

choice = int(input("Enter your choice (1-3): "))

angle = float(input("Enter angle in degrees: "))

# Convert degrees to radians
radian = math.radians(angle)

if choice == 1:
    print("Sin value =", math.sin(radian))

elif choice == 2:
    print("Cos value =", math.cos(radian))

elif choice == 3:
    print("Tan value =", math.tan(radian))

else:
    print("Invalid choice")