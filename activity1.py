import math

angle = float(input("Enter angle in degrees: "))

# Convert to radians
r = math.radians(angle)

# Calculate sin and cos
print("sin =", math.sin(r))
print("cos =", math.cos(r))