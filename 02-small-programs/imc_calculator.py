print("Welcome to the IMC calculator, please type the requested information: ")

while True:
    question = int(input("Type 1 if you want to use Kg or 2 to use lb: "))
    
    if question != 1 and question != 2:
        print("Invalid answer")
    else:
        break
    while True:
        weight = float(input("Type your weight: "))
        #weight calculations
        if question == 2:
            weight = weight / 2.2
            
        if weight < 2 or weight > 650:
            print("Insert a valid weight")
        else:
            break
        
        
    while True:
        height = float(input("Type your height: "))
        #height calculations
        if height > 3:
            height = height/100
            
        if height <= 1 or height >= 2.50:
            print("Insert a valid height")
        else:
            break


    #IMC prints 
    imc = weight / (pow(height, 2))
    print(f"Your IMC is: {imc:.2f}")
    if imc < 18.5:
        print("You are underweight.")
    elif imc < 25:
        print("Your weight is good.")
    elif imc < 30:
        print("You are overweight.")
    else:
        print("You are obese.")

