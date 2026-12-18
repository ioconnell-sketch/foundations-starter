""" Let's Mine Ore (starter code)

Name: (your name here)

TRACE QUESTION ANSWER (see the instructions):
(write your answer here)
"""
import random
SWORD = ["plank", "plank", "stick"] #a wooden sword needs 2 planks and 1 stick
TORCH = ["stick", "coal"]           #a torch needs 1 stick and 1 coal
#DO NOT MODIFY ABOVE THIS LINE:
#_______________________________________

def add_item(inventory, item, count): #3 inputs (list, string, int), no outputs
    """ Add Your DocString Here """

    #TODO: Add your own code here
    pass


def count_item(inventory, item): #2 inputs (list, string), 1 int output
    """ Add Your DocString Here """

    #TODO: Add your own code here
    pass


def can_craft(inventory, recipe): #2 inputs (both lists), 1 output (True or False)
    """ Add Your DocString Here """

    #TODO: Add your own code here
    pass


def remove_item(inventory, item, count): #3 inputs (list, string, int), no outputs
    """ Add Your DocString Here """

    #TODO: This code has a bug. Guess what it does first, then fix it.
    removed = 0
    for thing in inventory:
        if thing == item and removed < count:
            inventory.remove(thing)
            removed += 1


def craft(inventory, recipe, result): #3 inputs (list, list, string), 1 output (True or False)
    """ Add Your DocString Here """

    #TODO: Add your own code here
    pass


#DO NOT MODIFY ANYTHING BELOW THIS LINE:
#_______________________________________

def check_tasks():
    """ Runs a small test on each task and prints if it passed

    returns True only if every task passed """
    all_passed = True #turns False if any task fails

    #Task 1: add_item
    bag = ["bread"]
    add_item(bag, "coal", 3)
    if bag == ["bread", "coal", "coal", "coal"]:
        print("Task 1 add_item: passed")
    else:
        print("Task 1 add_item: not working yet")
        all_passed = False

    #Task 2: count_item
    if count_item(["coal", "stick", "coal"], "coal") == 2 and count_item([], "coal") == 0:
        print("Task 2 count_item: passed")
    else:
        print("Task 2 count_item: not working yet")
        all_passed = False

    #Task 3: can_craft (it also shouldn't change the list)
    bag = ["plank", "stick", "plank"]
    if can_craft(bag, SWORD) == True and can_craft(["plank", "stick"], SWORD) == False and bag == ["plank", "stick", "plank"]:
        print("Task 3 can_craft: passed")
    else:
        print("Task 3 can_craft: not working yet")
        all_passed = False

    #Task 4a: remove_item
    bag = ["coal", "coal", "stick"]
    remove_item(bag, "coal", 2)
    if bag == ["stick"]:
        print("Task 4a remove_item: passed")
    else:
        print("Task 4a remove_item: not working yet, the bag has", bag, "but should have ['stick']")
        all_passed = False

    #Task 4b: craft (should work when you have the items, and do nothing when you don't)
    bag = ["plank", "bread", "plank", "stick"]
    worked = craft(bag, SWORD, "wooden sword")
    short_bag = ["plank", "stick"]
    failed = craft(short_bag, SWORD, "wooden sword")
    if worked == True and failed == False and sorted(bag) == ["bread", "wooden sword"] and short_bag == ["plank", "stick"]:
        print("Task 4b craft: passed")
    else:
        print("Task 4b craft: not working yet")
        all_passed = False

    return all_passed


def play_game():
    """ Plays one night in the cave using your functions

    each turn you mine one item, lose 2 food, and eat bread if you are running low
    the game crafts a wooden sword and a torch as soon as you have the ingredients
    you win if you have both by the end of the night """
    finds = ["plank", "plank", "stick", "stick", "coal"] #everything you need to win is in here
    random.seed(7) #same seed every time, so the cave can always be won
    random.shuffle(finds) #mixes up the order you find things in

    inventory = ["wooden pickaxe"]
    add_item(inventory, "bread", 5) #starter pack: a pickaxe and 5 bread
    food = 6
    have_sword = False
    have_torch = False
    turn = 0

    for found in finds:
        turn += 1
        print("\nTurn", turn, "- you mine and find a", found)
        add_item(inventory, found, 1)
        food -= 2
        if food <= 2 and count_item(inventory, "bread") > 0:
            remove_item(inventory, "bread", 1)
            food += 4
            print("You eat 1 bread.")
        if not have_sword and can_craft(inventory, SWORD):
            craft(inventory, SWORD, "wooden sword")
            have_sword = True
            print("You craft a wooden sword!")
        if not have_torch and can_craft(inventory, TORCH):
            craft(inventory, TORCH, "torch")
            have_torch = True
            print("You craft a torch!")
        print("Food:", "#" * food)
        print("Inventory:", inventory)

    if have_sword and have_torch:
        print("\nYou win!! Game over...")
    else:
        print("\nNight fell before you were ready.")


def main():
    """ Checks your tasks first, then plays the game if they all pass """
    if check_tasks():
        play_game()
    else:
        print("\nFix the tasks above, then run the file again.")


if __name__ == "__main__":
    main()

