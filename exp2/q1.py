P = float(input("Enter Principal: "))
R = float(input("Enter Rate of Interest: "))
T = int(input("Enter Time: "))

SI = (P * R * T) / 100
CI = (P * (1 + R/100) ** T)-P

print("Simple Interest =", SI)
print("Compound Interest =", CI)