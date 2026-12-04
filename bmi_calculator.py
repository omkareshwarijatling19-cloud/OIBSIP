#BMI calculator
weight=float(input("Enter the weight in kilograms(kg): "))
height=float(input("Enter the height in meters(m): "))
#Calculate BMI
bmi=weight/(height*height)
print("Your BMI is:",bmi)
if(bmi<18.5):
    print("category:Underweight")
elif(bmi>=18.5 and bmi<=24.9):
    print("Category:Normal weight")
elif(bmi>=25 and bmi<=29.9):
    print("Category:Overweight")
else:
    print("Category:Obese")


