while True :
    number1 = float(input("enter first number:"))
    number2 = float(input("enter second number:"))
    print("select operation you want to perform")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    choice = int(input("enter choice(1/2/3/4/5):"))
    if choice == 5:
        print("Exiting the calculator. Goodbye!")
        break
    elif choice == 1:
        result=number1+number2
        print( "The addition og given two numbers is:",result)
    elif choice == 2:
        result=number1-number2
        print( "The subtraction of given two numbers is:",result)
    elif choice == 3:
        result=number1*number2
        print( "The multiplication of given two numbers is:",result)
    elif choice == 4:
        result=number1/number2
        print("The division of given two numbers is:", result)
else:
    print("Invalid choice. Please try again.")
