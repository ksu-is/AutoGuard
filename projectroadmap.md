# AutoGuard Project Roadmap

## Sprint 1: Research and Planning

For my project, AutoGuard, I explored an existing Python project called Smart VIN Decoder.

**Project Link:** https://github.com/ksu-is/Smart-VIN-Decoder

### What I Learned
After reviewing the code, I learned how Python can use the requests library to communicate with the NHTSA API and retrieve vehicle information using a VIN. The program also uses functions, dictionaries, loops, and conditional statements to manage user input and store VIN history.

### Testing
I successfully ran the Smart VIN Decoder program and tested its VIN decoding feature. The program retrieved vehicle information from the NHTSA API.

### How This Relates to AutoGuard
I plan to use a similar approach to implement VIN decoding in AutoGuard. However, my project will expand on this functionality by allowing users to estimate vehicle ownership costs, track maintenance expenses, and identify potential financial risks.

### Next Steps
My next goal is to begin developing AutoGuard's basic Python structure and implement VIN decoding.

## Sprint 2: Development Progress

- [DONE] Build and test the interactive main menu
- [DONE] Implement VIN input and validation
- [DONE] Connect to the NHTSA API
- [DONE] Extract and display vehicle information
- [DONE] Implement API error handling
- [DONE] Add vehicle search history 

## Sprint 3: Development Progress

- [DONE] Implement vehicle ownership cost calculator
- [DONE] Calculate monthly loan payments using the math module
- [DONE] Calculate monthly and annual ownership expenses
- [DONE] Implement financial input validation and error handling
- [DONE] Develop personalized financial risk assessment
- [DONE] Implement low, moderate, and high risk classifications
- [DONE] Test ownership cost and financial risk calculations
- [DONE] Create project introduction PowerPoint slide
- [DONE] Upload PowerPoint to GitHub repository
- [DONE] Submit PowerPoint in D2L

## Final Development: AutoGuard V1.0

- [DONE] Implement maintenance expense tracking
- [DONE] Record maintenance services, dates, and costs
- [DONE] Display maintenance history and total expenses
- [DONE] Connect ownership costs to financial risk assessment
- [DONE] Implement permanent data storage using JSON
- [DONE] Automatically save and load vehicle search history
- [DONE] Automatically save and load maintenance records
- [DONE] Configure .gitignore to exclude local user data
- [DONE] Correct menu prompts and application title
- [DONE] Test persistent data storage across application restarts
- [DONE] Remove duplicate imports and variable declarations

## Project Status

AutoGuard V1.0 is complete as a functional Python console application. The application allows users to retrieve vehicle information through the NHTSA API, estimate vehicle ownership costs, track maintenance expenses, and assess potential financial risks.

Vehicle search history and maintenance records are automatically saved locally using JSON, allowing users to access their records after restarting the application.

## Potential Future Improvements

- [ ] Integrate maintenance records into financial risk assessment
- [ ] Refine financial risk classification criteria
- [ ] Add maintenance record editing and deletion
- [ ] Improve maintenance date validation
- [ ] Support maintenance tracking for multiple vehicles