print("Welcome to AutoGuard!")
print("Vehicle Intellegence and Risk Analysis System")

while True: 
        print("\n--- AutoGuard Main Menu ---")
        print("1. Decode a VIN")
        print("2. Calculate Ownership Costs")
        print("3. Track Maintenance Expenses")
        print("4. Assess Financial Risk")
        print("5. Exit")

        choice = input("Select an option (1-5): ")
        
        if choice == "1":
            print("VIN decoding is coming soon!")
        elif choice == "2":
            print("Ownership cost calculator is coming soon!")
        elif choice == "3":
            print("Maintenance tracker is coming soon!")
        elif choice == "4":
            print("Financial risk assessment is coming soon!")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please select 1-5.")