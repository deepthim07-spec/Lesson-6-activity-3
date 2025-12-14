weight=float(input("Please enter your weight in kgs: "))
height=float(input("Please enter your height in cm: "))
bmi=weight/(height/100)**2
print("This is your",bmi,"BMI")
if bmi<=18.4:
    print("You are underweight")
elif bmi<=24.9:
    print("You are healthy")
elif bmi<=29.9:
    print("You are overweight")
elif bmi<=34.9:
    print("You are severly overweight")
elif bmi<=39.9:
    print("You are obese")
else:
    print("You are severly obese")