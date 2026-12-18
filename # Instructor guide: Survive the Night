# Instructor guide: Survive the Night

The time this game will take to complete is around 25 minutes, in pairs. The topic is conditionals.

Note: This is just inspired by Minecraft, so it unfortunately does not have all the choices, recipes, and activities that Minecraft has.

## Learning goals

1. **Trace** an `if` / `elif` / `else` chain to try to predict what the function will return.
2. **Write** conditions that match the rules of this version of Minecraft.

## Misconceptions this targets

- **A:** Students think every condition that is true will run. They miss that a later `if` can overwrite an earlier result, and that an `elif` gets skipped once an earlier branch has matched.
- **B:** Students read `and` / `or` like regular English, so they think `is_dark and has_sword` is true if either one is true.

## Materials

For this game you will need Python 3 on a computer for each pair, and these files:

- `activity/survive.py` (starter code, share with students)
- `activity/activity_student.md` (handout, share with students)
- `solutions/survive_solution.py` (just for you)

## How to run it

| Time | Step | What you do | What students do |
|---|---|---|---|
| 0 to 3 min | Setup | Make pairs, share the files, say "predict before you run" | Open `survive.py` and read the rules |
| 3 to 7 | 1 Predict | Ask for a show of hands for each answer, then have them run it | Write their guesses separately, then run the file |
| 7 to 11 | 2 Explain | Walk around and read their comments | Write which lines ran and why |
| 11 to 17 | 3 Correct | Only hint if they are stuck: "which rule should win?" | Fix `choose_action` and rerun |
| 17 to 23 | 4 And vs. or | Look at their tables before they switch `and` to `or` | Guess, check, switch, then write `is_safe` |
| 23 to 25 | 5 Win and wrap-up | Ask the debrief questions below | Run until they survive |

**Debrief questions:** When does the order of your `if` statements matter? How would you explain `and` vs. `or` to a friend who has never coded?

## What to look and listen for

**Step 1.** `choose_action(3, True, True)` really returns `"eat bread"`.

| What they guess | What it tells you |
|---|---|
| `"eat bread"` | The players see that the health check will overwrite the darkness result. |
| `"build shelter"` | This is incorrect, since the first true condition does not end the function (misconception A). |
| `"fight"` | This is incorrect, since the last branch does not automatically win and the `elif` does not always run (misconception A). |

**Step 2.** A good explanation names the lines. For example: "`is_dark` was True so action became build shelter, then `health < 5` was also True so it got overwritten with eat bread, and the `elif` was skipped." If you hear "it does both" or "it picks whichever is true," they still have A.

**Step 3.** Their fix should pass the first five checks. There are two correct ways: one `if` / `elif` / `else` chain, or separate `if` statements with the lowest priority rule first. Ask them to explain whichever they picked. If they just moved lines around until it passed, they might not get it yet.

**Step 4.** The correct tables are:

| is_dark | has_sword | and | or |
|---|---|---|---|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

If someone writes `True` under `and` for a row where only one input is True, that's B. If someone's `is_safe` uses `and`, it will fail the checks where only one input is True. That's a good moment to ask them why.

## Answer key

Before the fix, the five `choose_action` checks return: eat bread, fight, eat bread, fight, run. After the fix they return: build shelter, build shelter, eat bread, fight, run. The answer for `is_safe` is `return has_shelter or has_sword`.

