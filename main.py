
print("Welcome to Personal Expense Tracker!")

name = input("Enter your name: ")

print("Hello", name)

budget = float(input("Enter your daily budget: "))

expenses = []

count = int(input("How many expenses do you want to add? "))

for i in range(count):
    print("\nExpense", i + 1)

    amount = float(input("Enter expense amount: "))
    category = input("Enter expense category: ")

    expenses.append({
        "amount": amount,
        "category": category
    })

total = sum(item["amount"] for item in expenses)
remaining = budget - total

category_totals = {}

for item in expenses:
    category = item["category"].title()
    amount = item["amount"]

    if category in category_totals:
        category_totals[category] += amount
    else:
        category_totals[category] = amount

print("\n----- EXPENSE SUMMARY -----")
print("Name:", name)

for item in expenses:
    print(item["category"], ":", "Rs.", item["amount"])

print("\n----- CATEGORY TOTALS -----")

for category, amount in category_totals.items():
    print(category, ":", "Rs.", amount)

print("\nTotal Amount: Rs.", total)
print("Daily Budget: Rs.", budget)
print("Remaining Budget: Rs.", remaining)

if total <= budget:
    print("Status: Within Budget!")
else:
    print("Status: Budget Exceeded!")

with open("expenses.txt", "w") as file:
    file.write("PERSONAL EXPENSE TRACKER\n")
    file.write("Name: " + name + "\n")
    file.write("Total Expenses: " + str(count) + "\n")

    for item in expenses:
        file.write(
            item["category"] + " : Rs. " +
            str(item["amount"]) + "\n"
        )

    file.write("Total Amount: Rs. " + str(total) + "\n")
    file.write("Daily Budget: Rs. " + str(budget) + "\n")
    file.write("Remaining Budget: Rs. " + str(remaining) + "\n")

print("\nExpenses saved successfully!")
