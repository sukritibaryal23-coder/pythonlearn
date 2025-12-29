temp = int(input("Enter the temperature: "))
if temp >= 30:
    print(f"the temperature is {temp} degree Celsius")
    print("It's a hot day")
    print("Drink plenty of water")
elif temp <= 10 and temp > 0:
    print(f"the temperature is {temp} degree Celsius")
    print("It's a cold day")
    print("Wear warm clothes")
elif temp <= 0:
    print(f"the temperature is {temp} degree Celsius")
    print("It's freezing cold")
    print("Stay indoors")
else:
    print(f"the temperature is {temp} degree Celsius")
    print("It's not a hot day")
    print("Enjoy your day")
print("weather report ended")
