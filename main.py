# Dictionaries to be used

MENU = {
    "espresso": {"ingredients": {"water": 50, "coffee": 18}, "cost": 1.5}, 
    "latte": {"ingredients": {"water": 200, "coffee": 24, "milk": 150}, "cost": 2.5},
    "cappuccino": {"ingredients": {"water": 250, "coffee": 24, "milk": 100}, "cost": 3.0}, 
}
resources = {"water": 300, "milk": 200, "coffee": 100} # ml, ml, g
profit = 0.0

def is_resource_sufficient(order_ingredients):
    for item, required in order_ingredients.items():
        available = resources.get(item, 0)
        if  required > available:
            print(f"Sorry, there is not enough {item}.")
            return False
    return True

def process_coins():
    print("Please insert coins.")
    total = 0.0
    total += int(input("How many quarters: ")) * 0.25
    total += int(input("How many dimes: ")) * 0.10
    total += int(input("How many nickles: ")) * 0.05
    total += int(input("How many pennies: ")) * 0.01
    return total
    
def is_transaction_successful(money_recieved, drink_cost):
    if money_recieved >= drink_cost:
        change = round(money_recieved - drink_cost, 2)
        if change > 0:
            print(f"Here is ${change:.2f} in change.")
        global profit
        profit += drink_cost
        return True
    else:
        print("Sorry, that's not enough money. Money refunded.")
        return False
    
def make_drink(drink_name, order_ingredients):
    for item, amount in order_ingredients.items():
        resources[item] -= amount
    print(f"Here is your {drink_name} Enjoy!")
    
    

# Main While Loop
is_on = True
while is_on:
    choice = input("What would you like? (espresso/latte/cappuccino): ").lower().strip()
    if choice == 'off':
        is_on = False
    elif choice == "report":
        print(f"Water: {resources['water']} ml")
        print(f"Milk: {resources['milk']} ml")
        print(f"Coffee: {resources['coffee']} g")
        print(f"Money: ${profit:.2f}")
    elif choice in MENU:
        drink = MENU[choice]
        if is_resource_sufficient(drink['ingredients']):
            payment = process_coins()
            if is_transaction_successful(payment, drink["cost"]):
                make_drink(choice, drink["ingredients"])
    else:
        print("Invalid choice. Try espresso, latte, cappuccino, or 'report'/'off'.")
