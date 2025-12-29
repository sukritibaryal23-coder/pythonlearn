def greet():
    print("hello user")
    print("welcome to the program")

# def greet(f_name, l_name):
#     print(f"hello {f_name} {l_name}")
#     print("welcome to the program")

# greet("John", "Doe")

def greeting(name):
    return f"hello {name}"

message = greeting("Alice")
file=open("greeting.txt", "w")
file.write(message)

def increment(number, by):
    return number + by

# result =print(increment(5, by=3))

def multiply(*numbers):
    total = 1
    for number in numbers:
        total *= number
    return total



print(multiply(2, 3, 4, 5))