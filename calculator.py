# calculator.py
# A command-line calculator that mimics accounting statements

def add(x, y):
    """Adds two numbers."""
    return x + y

def subtract(x, y):
    """Subtracts two numbers."""
    return x - y

def multiply(x, y):
    """Multiplies two numbers."""
    return x * y

def divide(x, y):
    """Divides two numbers."""
    if y == 0:
        return "Cannot divide by zero!"
    return x / y

def balance(transactions):
    """Calculates the balance from a list of transactions."""
    total = 0
    for transaction in transactions:
        total += transaction
    return total

# Main function
if __name__ == "__main__":
    print("Accounting Calculator")
    while True:
        print("\nSelect operation:\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Balance Calculation\n6. Exit")

        choice = input("Enter choice(1/2/3/4/5/6): ")

        if choice in ('1', '2', '3', '4'):
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            if choice == '1':
                print(num1, "+", num2, "=", add(num1, num2))

            elif choice == '2':
                print(num1, "-", num2, "=", subtract(num1, num2))

            elif choice == '3':
                print(num1, "*", num2, "=", multiply(num1, num2))

            elif choice == '4':
                print(num1, "/", num2, "=", divide(num1, num2))

        elif choice == '5':
            transactions = []
            num_transactions = int(input("Enter number of transactions: "))
            for i in range(num_transactions):
                transaction = float(input(f"Enter transaction {i+1}: "))
                transactions.append(transaction)
            print("Balance =", balance(transactions))

        elif choice == '6':
            break
        else:
            print("Invalid input")