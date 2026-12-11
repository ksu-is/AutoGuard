import requests
import math
import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "autoguard_data.json")

vin_history = {} 
maintenance_history = []
total_monthly_cost = None

import requests
import math
import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "autoguard_data.json")

vin_history = {}
maintenance_history = []
total_monthly_cost = None

def load_data():
    global vin_history, maintenance_history

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                data = json.load(file)
                vin_history = data.get("vin_history", {})
                maintenance_history = data.get("maintenance_history", [])
        except (OSError, ValueError) as e:
            print("Error loading data:", e)


def save_data():
    data = {
        "vin_history": vin_history,
        "maintenance_history": maintenance_history
    }

    try:
        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)
        print("Data saved to:", DATA_FILE)
    except OSError as e:
        print("Error saving data:", e)

load_data()
print("Welcome to AutoGuard!")
print("Vehicle Intelligence and Risk Analysis System")

while True: 
        print("\n--- AutoGuard Main Menu ---")
        print("1. Decode a VIN")
        print("2. Calculate Ownership Costs")
        print("3. Track Maintenance Expenses")
        print("4. Assess Financial Risk")
        print("5. View Vehicle Search History")
        print("6. Exit")

        choice = input("Select an option (1-6): ") 
        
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
                 save_data()
                 print("Vehicle saved to search history!")       
        elif choice == "2":
                print("\n--- Ownership Cost Calculator ---")

                try:
                    purchase_price = float(input("Enter vehicle purchase price: $"))
                    down_payment = float(input("Enter down payment: $"))
                    interest_rate = float(input("Enter annual interest rate (%): "))
                    loan_months = int(input("Enter loan length in months: "))
                    insurance = float(input("Enter monthly insurance cost: $"))
                    gas = float(input("Enter monthly gas cost: $"))
                    maintenance = float(input("Enter estimated annual maintenance: $"))
                except ValueError:
                 print("Error: please enter valid numbers.")
                 continue
                if not all(math.isfinite(value) and value >= 0 for value in
                           [purchase_price, down_payment, interest_rate, insurance, gas, maintenance]):
                    print("Error: Enter valid, non-negative amounts.")
                    continue

                if down_payment > purchase_price:
                    print("Error: Down payment cannot exceed purchase price.")
                    continue

                if loan_months <= 0:
                    print("Error: Loan length must be greater than zero.")
                    continue
                loan_amount = purchase_price - down_payment
                monthly_rate = interest_rate / 100 / 12
                monthly_maintenance = maintenance / 12
                if interest_rate == 0:
                   monthly_payment = loan_amount / loan_months
                else:
                   power = math.pow(1 + monthly_rate, loan_months)
                   monthly_payment = (loan_amount * monthly_rate * power) / (power - 1)
                total_monthly_cost = monthly_payment + insurance + gas + monthly_maintenance
                total_annual_cost = total_monthly_cost * 12
                print("\n--- AutoGuard Ownership Cost Report ---")
                print(f"Monthly Loan Payment: ${monthly_payment:,.2f}")
                print(f"Monthly Insurance: ${insurance:,.2f}")
                print(f"Monthly Gas: ${gas:,.2f}")
                print(f"Monthly Maintenance: ${monthly_maintenance:,.2f}")
                print("---------------------------------------")
                print(f"Total Monthly Cost: ${total_monthly_cost:,.2f}")
                print(f"Total Annual Cost: ${total_annual_cost:,.2f}")
                
        elif choice == "3":
            print("\n--- Maintenance Expense Tracker ---")
            print("1. Add Maintenance Expense")
            print("2. View Maintenance History")
            print("3. Return to Main Menu")

            maintenance_choice = input("Select an option (1-3): ")

            if maintenance_choice == "1":
                service = input("Enter maintenance service: ").strip()
                date = input("Enter service date (MM/DD/YYYY): ").strip()

                try:
                    cost = float(input("Enter maintenance cost: $"))
                except ValueError:
                    print("Error: Please enter a valid number.")
                    continue

                if not service or not date or not math.isfinite(cost) or cost < 0:
                    print("Error: Invalid maintenance information.")
                    continue

                maintenance_history.append({
                    "service": service,
                    "date": date,
                    "cost": cost
                })
                save_data()
                print("Maintenance expense saved successfully!")

            elif maintenance_choice == "2":
                if not maintenance_history:
                    print("No maintenance expenses recorded.")
                else:
                    print("\n--- Maintenance History ---")
                    for record in maintenance_history:
                        print(f"{record['date']} - {record['service']}: ${record['cost']:,.2f}")
                    total = sum(record["cost"] for record in maintenance_history)
                    print(f"\nTotal Maintenance Expenses: ${total:,.2f}")

            elif maintenance_choice != "3":
                print("Invalid option.")

        elif choice == "4":
            print("\n--- Financial Risk Assessment ---")

            try:
                income = float(input("Monthly take-home income: $"))
                expenses = float(input("Monthly non-vehicle expenses: $"))
                if total_monthly_cost is not None:
                    print(f"Calculated monthly vehicle cost: ${total_monthly_cost:,.2f}")
                    use_saved = input("Use this amount? (y/n): ").strip().lower()

                    if use_saved == "y":
                        vehicle_cost = total_monthly_cost
                    else:
                        vehicle_cost = float(input("Monthly vehicle cost: $"))
                else:
                    vehicle_cost = float(input("Monthly vehicle cost: $"))
                savings = float(input("Emergency savings: $"))
            except ValueError:
                print("Error: Please enter valid numbers.")
                continue

            if not all(math.isfinite(v) and v >= 0 for v in
                       [income, expenses, vehicle_cost, savings]) or income == 0:
                print("Error: Invalid financial information.")
                continue

            cost_percentage = (vehicle_cost / income) * 100
            remaining_income = income - expenses - vehicle_cost

            if cost_percentage >= 25 or remaining_income <= 0:
                risk = "High"
            elif cost_percentage >= 15 or savings < vehicle_cost * 3:
                risk = "Moderate"
            else:
                risk = "Low"

            print("\n--- AutoGuard Financial Risk Report ---")
            print(f"Vehicle Cost to Income: {cost_percentage:.2f}%")
            print(f"Remaining Monthly Income: ${remaining_income:,.2f}")
            print(f"Emergency Savings: ${savings:,.2f}")
            print(f"Financial Risk Level: {risk}")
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