import requests
vin_history = {} 

print("Welcome to AutoGuard!")
print("Vehicle Intellegence and Risk Analysis System")

while True: 
        print("\n--- AutoGuard Main Menu ---")
        print("1. Decode a VIN")
        print("2. Calculate Ownership Costs")
        print("3. Track Maintenance Expenses")
        print("4. Assess Financial Risk")
        print("5. View Vehicle Search History")
        print("6. Exit")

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
                 try:
                     response = requests.get(url, timeout=10)
                     response.raise_for_status()
                     data = response.json()
                     result = data["Results"][0]

                 except (requests.exceptions.RequestException, ValueError, KeyError, IndexError):
                     print("Error: Unable to retrieve vehicle information.")
                     continue

                 print("\n--- AutoGuard Vehicle Report ---")
                 print("Year:", result.get("ModelYear") or "Unknown")
                 print("Make:", result.get("Make") or "Unknown")
                 print("Model:", result.get("Model") or "Unknown")
                 print("Trim:", result.get("Trim") or "Unknown")
                 print("Body Type:", result.get("BodyClass") or "Unknown")
                 print("Cylinders:", result.get("EngineCylinders") or "Unknown")
                 print("Horsepower:", result.get("EngineHP") or "Unknown")
                 print("Fuel Type:", result.get("FuelTypePrimary") or "Unknown")
                 print("Transmission:", result.get("TransmissionStyle") or "Unknown")
                 vin_history[vin] = result
                 print("Vehicle saved to search history!")       
        elif choice == "2":
            print("Ownership cost calculator is coming soon!")
        elif choice == "3":
            print("Maintenance tracker is coming soon!")
        elif choice == "4":
            print("Financial risk assessment is coming soon!")
        elif choice == "5":
            if not vin_history:
                 print("No vehicles in search history.")
            else:
                 print("\n--- Vehicle Search History ---")
                 for saved_vin, vehicle in vin_history.items():
                    print(saved_vin, "-", vehicle.get("ModelYear"),
                          vehicle.get("Make"), vehicle.get("Model"))

        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please select 1-6.")