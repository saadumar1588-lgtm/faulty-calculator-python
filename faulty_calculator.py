print ("enter your first number: ")
num1 = int(input())
print(" Enter your second number: ")
num2 = int(input())

print (" Select the operation you want to perfom: \n")
print("1. Add\n"
      "2. Subtract\n"
      "3. Multiply\n"
      "4. Divide\n")
operation = input("Enter your choice: ")

if num1==45 and num2==3 and operation == "3":
    print("555")
elif num1==56 and num2==9 and operation == "1":
    print("77")
elif num1==56 and num2==6 and operation == "4":
    print("400")
else:
    if operation == "1":
        print(num1 + num2)
    elif operation == "2":
            print(num1 - num2)
    elif operation == "3":
            print(num1 * num2)
    elif operation == "4":
            print(num1 / num2)   
