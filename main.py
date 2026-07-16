import money_machine
from coffee_maker import CoffeeMaker
from menu import Menu
from money_machine import MoneyMachine

coffee_maker_object = CoffeeMaker()
money_machine_object = MoneyMachine()
menu_object = Menu()

while True:
    user_drink_input = input(f"What would you like? ({menu_object.get_items()}):")

    if user_drink_input == "off":
        break

    if user_drink_input == "report":
        coffee_maker_object.report()
        money_machine_object.report()
        continue

    if (
        user_drink_input == "espresso"
        or user_drink_input == "latte"
        or user_drink_input == "cappuccino"
    ):
        # get hold of the menuitem object
        # now we know its name, its cost and its ingredients
        drink = menu_object.find_drink(user_drink_input)

        # check ir resources are enough
        if coffee_maker_object.is_resource_sufficient(drink):
            # if resources are enough, ask the user for coins
            if money_machine_object.make_payment(drink.cost):
                # if payment is accepted, make the coffee
                coffee_maker_object.make_coffee(drink)
            else:
                continue
