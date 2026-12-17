num1 = float(input("Enter the value of num 1 = "))
num2 = float(input("Enter the value of num 2 = "))
print ("select the operation u wanna do")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
choice = input ("enter ur choice =")
if(choice == "1"):
    result = num1 + num2
    print("The result is:", result)
elif(choice == "2"):
    result = num1 - num2
    print("The result is:", result)
elif(choice == "3"):
    result = num1 * num2
    print("The result is:", result)
elif(choice == "4"):
    result = num1 / num2
    print("The result is:", result)
else:
    print("Invalid choice")