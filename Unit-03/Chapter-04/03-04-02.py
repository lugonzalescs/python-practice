count = 0

while count < 5:
    num1 = input("Enter first number (or)quit): ")
    
    if num1 == "quit":
        break
    num2 = input("Enter second number: ")
    
    if num2 == "quit":
        break
    total = int(num1) + int(num2)
    print(total)
    
    count += 1
    
if count == 5:
    print("I'm tired. goodbye")