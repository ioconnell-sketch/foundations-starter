# Homework: Let's Mine Ore

The night is approaching in this Minecraft world. Your starter pack is just a wooden pickaxe and 5 bread. Your goal is to mine what you can find and craft a wooden sword and a torch so you will be able to face the dark.

The starter code already has the game loop, and the save is seeded so it is always possible to win. Your objective is to write the item functions that will allow the game to come alive. Once all four tasks are correct, the game will print `You win!! Game over...`

## Learning outcomes

By the end of this homework you should be able to:

1. **Write** functions that add, count, and remove items from a list.
2. **Debug** a loop that skips items when it removes from a list.
3. **Trace** how the inventory gains and loses items as the game runs.

## Getting started

Please open `OConnell_HW.py` and run the code. Right now the code just prints which tasks are not working yet. Rerun it after each task and watch the tasks get marked as `passed`.

- Write your code in the section between the two `DO NOT MODIFY` lines. Please do not change the `DO NOT MODIFY` lines.
- Remove each `pass` once you have finished writing your code and checked for errors.
- Replace each `Add Your DocString Here` with a docstring that says what the function does.
- Add comments so if someone else played the game they would be able to follow your code.
- Remember that the inventory is a list of strings like `["wooden pickaxe", "bread", "bread"]`.

## Tasks (about 20 to 30 lines of code in total)

### Task 1: `add_item(inventory, item, count)`

Add `item` to the end of `inventory`, `count` times. Nothing will be returned and the list is now changed.

Example: adding 4 `"coal"` to an empty list makes `["coal", "coal", "coal", "coal"]`.

### Task 2: `count_item(inventory, item)`

Return how many times `item` is in `inventory`. It is recommended that you use a loop or the list method `.count()`.

### Task 3: `can_craft(inventory, recipe)`

Return `True` if the inventory has the needed ingredients and `False` if it doesn't. Do not change the items in the inventory.

If you have never played Minecraft, the recipe for crafting a wooden sword is `["plank", "plank", "stick"]`, so one plank is not enough. This also applies to other recipes that may require two of the same item.

### Task 4: `remove_item` and `craft`

**Part a: debug `remove_item(inventory, item, count)`.** This function removes `item` from the inventory `count` times. The code has a bug you can fix.

1. Before you change anything, try to guess what is left after `remove_item(["coal", "coal", "stick"], "coal", 2)`.
2. Run the file and see why the result is not what the function was supposed to give you. Explain why in a comment.
3. Fix the function.

**Part b: write `craft(inventory, recipe, result)`.**

- If the current inventory is missing an ingredient, do not change anything and return `False`.
- Otherwise remove each of the ingredients, add the `result`, and return `True`.
- Edit the same list that was just passed in. Do not write a new one.

## Watch out

Please be careful. `append` and `remove` will change the list but return `None`, so if you write `inventory = inventory.append(item)` it will erase your list.

## Trace question

Now you are ready to run your finished game. Please check if there are any formatting or code errors in the edits you have made once you run it, and identify and resolve the issues. In the trace answer box, choose two turns in a row. For each one, say which items the inventory gained or lost and which functions are responsible.

## Example output

The first few lines of the completed game will look like this:

```
Task 1 add_item: passed
Task 2 count_item: passed
Task 3 can_craft: passed
Task 4a remove_item: passed
Task 4b craft: passed

Turn 1 - you mine and find a coal
Food: ####
Inventory: ['wooden pickaxe', 'bread', 'bread', 'bread', 'bread', 'bread', 'coal']
```

and the last line is `You win!! Game over...`

## Optional challenge: desserts

Your `craft` function should work for any recipe. Try these in a separate test of your own design:

- Cookie: `["wheat", "wheat", "cocoa beans"]`
- Pumpkin pie: `["pumpkin", "sugar", "egg"]`
- Cake: `["milk bucket", "milk bucket", "milk bucket", "sugar", "sugar", "egg", "wheat", "wheat", "wheat"]`
