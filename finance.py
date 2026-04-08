import math

# Display menu
print("Investment - to calculate the amount of interest you'll earn on")
print("your investment.")
print("Bond       - to calculate the amount you'll have to pay on a home")
print("loan.")

# Get user choice (case insensitive)
choice = input("\nEnter either 'investment' or 'bond' from the menu above to proceed: ").lower()

# ---------------- INVESTMENT ----------------
if choice == "investment":
    # Get inputs
    P = float(input("Enter the amount of money you are depositing: "))
    rate = float(input("Enter the interest rate (e.g. 8 for 8%): "))
    t = int(input("Enter the number of years you plan on investing: "))
    
    interest = input("Do you want 'simple' or 'compound' interest? ").lower()
    
    # Convert rate to decimal
    r = rate / 100

    # Simple Interest
    if interest == "simple":
        A = P * (1 + r * t)
        print(f"\nTotal amount after {t} years (Simple Interest): R{A:.2f}")
    
    # Compound Interest
    elif interest == "compound":
        A = P * math.pow((1 + r), t)
        print(f"\nTotal amount after {t} years (Compound Interest): R{A:.2f}")
    
    else:
        print("Invalid interest type. Please choose 'simple' or 'compound'.")

# ---------------- BOND ----------------
elif choice == "bond":
    # Get inputs
    P = float(input("Enter the present value of the house: "))
    rate = float(input("Enter the annual interest rate (e.g. 7 for 7%): "))
    n = int(input("Enter the number of months to repay the bond: "))
    
    # Convert to monthly interest rate
    i = (rate / 100) / 12

    # Calculate repayment
    repayment = (i * P) / (1 - (1 + i) ** (-n))

    print(f"\nYour monthly bond repayment will be: R{repayment:.2f}")

# ---------------- INVALID INPUT ----------------
else:
    print("Invalid input. Please enter 'investment' or 'bond'.")
