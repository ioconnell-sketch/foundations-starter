# CSC110 Final Activities | Foundations Path

# Minecraft Survival

By Issy O'Connell. This is my CSC110 Minecraft-inspired Learning by Crafting project.

## Homework: Let's Mine Ore (lists with loops)

For the homework assignment, students will write the item functions that allow the game to run. This includes adding items, counting them, checking recipes, removing items, and crafting.

**Learning outcomes**

- Write functions that add, count, and remove items from a list.
- Debug a loop that skips items when removing from a list.
- Trace how the inventory gains and loses items as the game runs.

## In-class activity: Survive the Night (conditionals)

For the activity portion of my project, pairs will try to predict what a buggy function returns, explain why, and fix it. Afterward, they will practice `and` and `or`.

**Misconceptions addressed**

- A: Every condition that is true will run, and the order does not matter (a later `if` can overwrite an earlier result, and `elif` is skipped once a branch has matched).
- B: `and` and `or` work like everyday English, so `is_dark and has_sword` is true if either one is true.

## How to run

You need Python 3. There is nothing to install.

```
python3 homework/OConnell_HW.py
python3 activity/survive.py
python3 solutions/OConnell_HW_solution.py
python3 solutions/survive_solution.py
```

The homework starter prints `Not yet! Check your four functions and try again.` until the four functions are written. The solution plays the game until it prints `You win!! Game over...`. The activity file fails two tests until the bug is fixed, and the activity solution prints `You survived until dawn!`.

## Where everything is

| Folder | File | What it is |
|---|---|---|
| homework | `HW_instructions.md` | Student instructions and learning outcomes |
| homework | `OConnell_HW.py` | Starter code for students |
| activity | `survive.py` | Student file for the activity (includes the step prompts) |
| (main folder) | `ACTIVITY_GUIDE.md` | Instructor guide: learning goals, materials, steps, and what to look for |
| solutions | `OConnell_HW_solution.py` | Example solution for the homework |
| solutions | `survive_solution.py` | Example solution for the activity |

The activity needs no physical materials.
