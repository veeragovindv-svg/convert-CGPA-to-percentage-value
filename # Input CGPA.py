# Input CGPA
cgpa = float(input("Enter your CGPA : "))
print("enter the cgpa",cgpa)

# Conversion formula (This is a common formula, but the exact formula may vary depending on the institution)
percentage = (cgpa - 0.75) * 10

print(f"A CGPA of {cgpa} is approximately equal to {percentage:.2f}%.")