again = "yes"

while again == "yes":
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    
    total = num1 + num2
    
    print ("The sum is:", total)
    
    again = input("Would you like to run the program again? (yes/no): ")
print("Program ended.")