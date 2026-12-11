# AutoGuard
### Vehicle Intelligence and Risk Analysis System

AutoGuard is a Python console application designed to help vehicle buyers and owners make informed financial decisions by retrieving vehicle information, estimating ownership costs, tracking maintenance expenses, and assessing potential financial risks.

## Project Motivation

AutoGuard was inspired by my personal experience with unexpected vehicle repair expenses. I wanted to develop an application that helps users better understand the financial responsibilities associated with purchasing and maintaining a vehicle.

## Features

### VIN Decoder
- Retrieves vehicle specifications using the NHTSA vPIC API.
- Validates 17-character vehicle identification numbers.
- Displays vehicle year, make, model, trim, engine specifications, and more.

### Ownership Cost Calculator
- Calculates monthly vehicle loan payments.
- Estimates insurance, fuel, and maintenance expenses.
- Displays estimated monthly and annual ownership costs.

### Maintenance Expense Tracker
- Records maintenance services, dates, and expenses.
- Displays maintenance history.
- Calculates total recorded maintenance expenses.

### Financial Risk Assessment
- Evaluates vehicle affordability based on income, expenses, and emergency savings.
- Classifies financial risk as low, moderate, or high using predefined rules.
- Integrates with the ownership cost calculator.

### Persistent Data Storage
- Automatically saves vehicle search history and maintenance records using JSON.
- Restores saved records when the application restarts.
- Excludes local user data from GitHub using .gitignore.

## Technologies Used

- Python
- NHTSA vPIC API
- Requests library
- JSON
- Math module
- OS module
- Git and GitHub

## Installation and Usage

1. Clone the repository:

       git clone https://github.com/ksu-is/AutoGuard.git

2. Navigate to the project directory:

       cd AutoGuard

3. Install the required dependency:

       pip install requests

4. Run the application:

       python3 autoguard.py

## Project Status

AutoGuard V1.0 is complete as a functional Python console application.

## Limitations

Financial risk classifications are based on simplified rules and are intended for informational purposes rather than professional financial advice.

## References

- NHTSA vPIC API: https://vpic.nhtsa.dot.gov/api/
- Smart VIN Decoder: https://github.com/ksu-is/Smart-VIN-Decoder

## Developer

Jarod Thomas

Information Systems | Kennesaw State University
