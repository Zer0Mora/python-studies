temp = float(input("What is the temperature outside?: "))

if not(temp >= 0 and temp <= 30):
    print("The temperature is bad today...")
    print("Stay inside!")
elif (temp < 0 or temp > 30):
    print("The temperature is good today!")
    print("You can go outside!")