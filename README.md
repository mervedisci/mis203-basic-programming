# mis203-basic-programming

Name: Merve Dişci

Student Number: 2504109075

Department: Management Information Systems

Course Name: MIS203 Basic Programming


## Week01
It asks for basic student and career info from the user and prints a clean profile on the screen.

## Week02
AI Tool Used: ChatGPT

Prompt Used: After the loop ends, print the number of students and the average score, rounded to 2 decimal places

What did I change: I wrote the code myself at first but I couldn't remember to get the average.

What does break do in my program: It exits the loop immediately; if you didn't enter, it prints 'No student entered.', if you entered students, it prints 
the score letter and how many student you entered and average score.


## Week03
AI Tool Used: Gemini  
Prompt Used:
Create a Python program named ticket_office.py that sells cinema tickets in a loop using inputs, type conversion, f-strings, and conditions (if/elif/else). 
Validate age (0-120), day (weekday/weekend), and student status (yes/no). 
Apply discounts in order: <6 (100% Free), >=65 (50% Senior), 6-12 (40% Child), Student <=25 (30% Student), Else (0% Standard). 
Keep track of total tickets sold, revenue, average price, and free tickets.

What did you change?  
I adjusted the output messages to make sure they matched the exact required format.
I also added a try-except block for the age input so the program wouldn't crash if someone entered a letter instead of a number.

Tests:  
Customer name (q to quit): Ali  
Age: 20  
Day (weekday/weekend): weekend  
Student (yes/no): yes  
Ali: 175.00 TRY (Student)  
Customer name (q to quit): Zeynep  
Age: 5  
Day (weekday/weekend): weekend  
Student (yes/no): no  
Zeynep: 0.00 TRY (Free)  
Customer name (q to quit): Tuğçe  
Age: 6  
Day (weekday/weekend): weekday  
Student (yes/no): yes  
Tuğçe: 120.00 TRY (Child)  
Customer name (q to quit): q  
Tickets sold: 3  
Total revenue: 295.00 TRY  
Average price: 98.33 TRY  
Free tickets: 1  

Why does the order of the rules matter?
The order is important because Python stops checking conditions as soon as it finds the first true one. If we put the Student rule before the Child rule,
a 10-year-old student would get the 30% Student discount instead of the 40% Child discount that they actually deserve.

## Week04 
AI Tool Used: Gemini  
Prompt Used: Write a Python script for a Smart Budget & Spending Analyst that handles monthly budgets, categorizes expenses with validation, includes randomized financial surprise events, and prints a formatted summary report.  

What I changed: I added robust input validation loops with try-except blocks, restricted negative expense entries, and applied :.2f f-string formatting for currency precision.

Tests:  
Input: Budget = 2500, Rent = 1000, Food = 500, Entertainment = 200.  
Result: Total expenses equaled $1700.00, correctly subtracted from the budget alongside the randomized surprise event.  
Input: Entering "two thousand" for the budget.  
Result Caught ValueError and successfully defaulted to $1000.0.  
Input: Entering "-50" for an expense category.  
Result: Triggered validation warning ("Expense cannot be negative! Try again.") and re-prompted the user.  

Why does the order of the rules matter?  
The order of the rules matters because the code needs to ask for inputs and fix any errors first before it can accurately calculate the final results.


## Week 08 - Campus Cafe Order Desk

### AI Tool Used:

Gemini

### Prompt Used:

Build Campus Cafe Order Desk program (cafe.py, storage.py, main.py, and data/menu.txt) with MenuItem and
Order classes, text file persistence, and menu, order, history, report, quit commands.

### What did I change?

I reviewed the input validation in main.py and the 300 TRY discount rule in cafe.py, and replaced the sample menu with my own 9 products.

### Tests:

#### Discount boundary: 

Subtotal 300.00 TRY -> 30.00 TRY discount, total 270.00 TRY; subtotal 299.00 TRY -> 0.00 TRY discount, total 299.00 TRY.

#### Invalid order inputs:

Entered code X99, quantity abc, and quantity 0 -> printed Unknown code., Enter a whole number., and Quantity must be at least 1. without crashing.

#### Persistence & report: 

Restarted the program after 4 orders and ran history and report -> 
showed all 4 orders, Revenue: 1425.50 TRY, Best seller: Brownie (4), Low stock: Brownie (4), and updated stock in menu.txt.

### Why three files? 

cafe.py holds the MenuItem and Order classes along with stock and discount rules, 
storage.py handles reading and writing menu.txt, orders.txt, and report.txt inside data/, 
and main.py runs the interactive menu loop and input validation. 
Separating the program into three files gives each file one clear job, making the code easier to read, test, and maintain than one long file.
