import requests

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
            vin = input("Enter your 17-character VIN: ").strip().upper()
            if len(vin) != 17:
                 print("Error: VIN must be 17 characters long.")
            elif not vin.isascii() or not vin.isalnum():
                 print("Error: VIN must contain only letters and numbers.")
            elif any(letter in vin.upper() for letter in "IOQ"):
                print("Error: VIN cannot contain I, O, or Q.")
            else:
                 print(("VIN format is valid!"))
                 url = f"https://vpic.nhtsa.dot.gov/api/vehicles/DecodeVinValues/{vin}?format=json"
                 response = requests.get(url)
                 data = response.json()
                 print(response.status_code)    
                 print(data)        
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