#CODSOFT - Task 2
#CODSOFT - Task 2: Calculator
#Created by Sanjana

print("--- CALCULATOR ---")

while True:
    print("\nChoose operation: ")
    print("1. Add(+)")
    print("2. Subtract(-)")
    print("3. Multiply(*)")
    print("4. Divide(/)")
    print("5. Exit")
    
    choice = input("Choose option (1-5): ").strip()
    
    if choice == "5":
        print("Bye! Calculator closed.")
        break
    
    if choice not in ["1", "2", "3", "4"]:
        print("Please choose 1 to 5 only.")
        continue
    
    num1 = float(input("Enter first number: ").strip()) 
    num2 = float(input("Enter second number: ").strip())
    
    if choice == "1":
        print(f"Result: {num1} + {num2} = {num1 + num2}")
    
    elif choice == "2":
        print(f"Result: {num1} - {num2} = {num1 - num2}")
        
    elif choice == "3":
        print(f"Result: {num1} * {num2} = {num1 * num2}")
        
    elif choice == "4":
        if num2 == 0:
            print("Cannot divide by zero!")
        else:
            print(f"Result: {num1} / {num2} = {num1 / num2}")
        