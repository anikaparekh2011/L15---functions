def welcome():
    print("welcome to Anika's art store!!")

welcome()

price_per_item = float(input("Enter the price for the item: " ))
number_of_items = int(input("enter how many items you would like to buy: "))

def calculate_total(price, items):
    total = price * items 
    return total

total = calculate_total(price_per_item, number_of_items)

print(f"The total is {total}")

round_total = round(total, 2)
print(f"the rounded total is {round_total}")

amount = float(input("enter the amount of money needed to pay: "))

def calculate_change(amount, total):
    change = total - amount
    return change

change1 = calculate_change(amount, round_total)
print(f"you have {change1} dollars left to pay")


print("Have a nice day!")