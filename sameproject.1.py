menu = {
    'Pizza': 120,
    'Burger': 80,
    'Salad': 70,
    'Coffee': 35,
}
#greeting the user and displaying the menu
print("Welcome to our Restaurant, Here is our menu")
print("")
print("Pizza: Rs120\nBurger: Rs80\nSalad: Rs70\nCoffee: Rs35")

order_total = 0

while True:
    item = input("What do you want to order? : ")

    if item in menu:
        order_total += menu[item]
        print(f"Your item {item} has been added to your order.")
    else:
        print(f"Ordered item {item} is not available yet.")

    another_item = input("Do you want to order another item? (yes/no) : ")

    if another_item.lower() == "no":
        break

print(f"Your total order amount is: Rs{order_total}")