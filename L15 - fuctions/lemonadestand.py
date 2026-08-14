def greet_customer():
    print("Welcome to my lemonade stand")

greet_customer()

price_per_cup = float(input("enter the price per cup: "))
cups_sold = int(input("How many cups have to sold?: "))

def calculate_total(price, cup):
    total = price * cup
    return total
total = calculate_total(price_per_cup, cups_sold)
print(total)

rounded_total = round(total, 2)
print(rounded_total)

amount = float(input("enter the amount given by the customer: "))

def change_due(paid, total):
    change = paid - total
    return change    

changedue = change_due(amount, rounded_total)
print(changedue)

rounded_change = round(changedue, 2)
print(rounded_change)

print("Have a nice day!!")


