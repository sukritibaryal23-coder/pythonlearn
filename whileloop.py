# command=""
# while command.lower() != "quit":
#     command = input(">")
#     print(f"You entered: {command}")

while True:
    command = input(">")
    if command.lower() == "quit":
        break
    print(f"You entered: {command}")