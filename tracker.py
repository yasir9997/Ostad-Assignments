print("Welcome to Daily Life Tracker Program")

#Your basic informations:
input("Your name:")
int(input("Total available hours for today:"))
float(input("Your daily budget:"))
#Daily activity input:
int(input("How many hours will you spend on studying Python:"))
int(input("How many hours will you spend on practicing coding:"))
int(input("How many hours will you spend on other activities:"))
#Expense input:
float(input("The amount of your Food expense:"))
float(input("The amount of your Transportation expense:"))
float(input("The amount of your other expense:"))
#Time plannig check:
X = int(input("Total planned hours:"))
Y = int(input("Available hours:"))
if X>Y:
    print("You have planned more hours than available.")
else:
    print("Your daily plan is realistic.")

#Budget check
Expense = float(input("Enter your total expense:"))
Budget = float(input("Enter your daily budget:"))
if Expense>Budget:
    print("You have exceeded your daily budget")
else:
    print("You are within your daily budget")
#Final summary output
name = input("Enter your name:")
print("Hello", name)
hours = int(input("Enter hours"))
print("Total planned hours", hours)
available = int(input("Enter hours:"))
print("Available hours", available)
expense = int(input("Enter expense:"))
print("Total Expenses", expense)
budget = int(input("Enter budget"))
print("Remaining budget",budget)
