def analyze_transactions(transactions):
    income = []
    expenses = []

    total_income = 0
    total_expenses = 0

    income_number = 0
    expense_number = 0

    for transaction in transactions:
        if transaction > 0:
            income.append(transaction)
            income_number += 1
            total_income += transaction

        elif transaction < 0:
            expense = abs(transaction)

            expenses.append(expense)
            expense_number += 1
            total_expenses += expense

    net_balance = total_income - total_expenses

    return {
        "income": income,
        "expenses": expenses,
        "total_income": total_income,
        "total_expenses": total_expenses,
        "net_balance": net_balance,
        "income_number": income_number,
        "expense_number": expense_number
    }


# Testing
transactions = [5000, -1200, 3000, -800, 2500, -1500]

results = analyze_transactions(transactions)

print(f"Total income: ${results['total_income']}")
print(f"Total expenses: ${results['total_expenses']}")
print(f"Net balance: ${results['net_balance']}")
print(f"Number of income transactions: {results['income_number']}")
print(f"Number of expense transactions: {results['expense_number']}")