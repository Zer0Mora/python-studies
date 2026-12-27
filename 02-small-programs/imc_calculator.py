print("Welcome to the IMC calculator, please type the requested information: ")
weight = float(input("Type your weight in Kg: "))
height = float(input("Type your height: "))

if height > 3:
    height = height/100

imc = weight / (pow(height, 2))
print(f"{imc:.2f}")
if imc < 18.5:
    print("You are underweight.")
elif imc < 25:
    print("Your weight is good.")
elif imc < 30:
    print("You are overweight.")
else:
    print("You are obese.")
