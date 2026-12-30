print("Welcome to the tip calculator")

total_bill = float(input("What was the total bill? $"))

tip = float(input("What percentage tip would you like to give? 10, 12 or 15?"))

split = int(input("How many splits would you like? "))

while split <= 0:
    split = int(input("Enter at least one person: "))

tip_amt = total_bill * (tip/100)

tip_split = tip_amt / split

print(f"Each person should pay: ${total_bill / split + tip_split:.2f}")
