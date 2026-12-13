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
