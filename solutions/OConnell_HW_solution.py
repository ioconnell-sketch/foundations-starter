Let's Mine Ore (example solution)

Name: Issy O'Connell

References: none. All code in this file was written by me.
The only import is random, which the provided play_game function uses to
shuffle the order of the items you find (with a fixed seed so it is always the same).

TRACE QUESTION ANSWER:
On turn 2 the player finds a plank. add_item adds it to the end of the inventory.
Food drops from 4 to 2, so the game eats bread: remove_item takes one "bread" out.
Then the game checks can_craft for the sword and the torch, and neither is possible yet.
"""
import random
SWORD = ["plank", "plank", "stick"] #a wooden sword needs 2 planks and 1 stick
TORCH = ["stick", "coal"]           #a torch needs 1 stick and 1 coal
#DO NOT MODIFY ABOVE THIS LINE:
#_______________________________________

def add_item(inventory, item, count): #3 inputs (list, string, int), no outputs
    """ Adds an item to the inventory count times

    loops count times and appends the item to the end of the list each time
    the list gets changed directly, so there is nothing to return """
    for i in range(count): #i isn't used, the loop just repeats count times
        inventory.append(item)


def count_item(inventory, item): #2 inputs (list, string), 1 int output
    """ Counts how many times an item is in the inventory

    starts a total at 0 and adds 1 every time something in the list matches
    returns the total """
    total = 0
    for thing in inventory:
        if thing == item: #only counts the matches
            total += 1
    return total


def can_craft(inventory, recipe): #2 inputs (both lists), 1 output (True or False)
    """ Checks if the inventory has everything the recipe needs

    goes through each ingredient in the recipe
    compares how many the recipe needs to how many the inventory has
    returns False as soon as one ingredient is short, otherwise True
    does not change the inventory """
    for ingredient in recipe:
        if count_item(inventory, ingredient) < count_item(recipe, ingredient):
            return False #not enough of this ingredient
    return True #nothing was short, so we have it all


def remove_item(inventory, item, count): #3 inputs (list, string, int), no outputs
    """ Removes an item from the inventory count times

    loops count times instead of looping over the list itself
    (changing a list while you loop over it makes Python skip items)
    each time, removes one copy of the item if it is there """
    for i in range(count):
        if item in inventory: #remove crashes if the item isn't in the list, so check first
            inventory.remove(item)


def craft(inventory, recipe, result): #3 inputs (list, list, string), 1 output (True or False)
    """ Crafts an item if the inventory has what the recipe needs

    returns False and changes nothing if an ingredient is missing
    otherwise removes each ingredient, adds the result, and returns True
    changes the list directly """
    if not can_craft(inventory, recipe):
        return False
    for ingredient in recipe:
        remove_item(inventory, ingredient, 1) #one at a time so repeats (like 2 planks) all get removed
    add_item(inventory, result, 1)
    return True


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

