# Activity: Survive the Night

For this game you will work in pairs. This game will take around 25 minutes. Open `survive.py`. **Do not run the code until a step tells you to.**

The rules for the night, in order:

1. If it is dark, build shelter.
2. Otherwise, if health is below 5, eat bread.
3. Otherwise, if you have a sword, fight.
4. Otherwise, run.

## Step 1: Predict

Each of you please write down what you believe `choose_action(3, True, True)` will return. Do not run anything before writing down your answer. Then you can run the file and read the first line. If either or both of you predicted correctly, the player who was right gets one point. If neither guessed correctly, neither partner gets a point.

| | My prediction | Partner's prediction | Actual |
|---|---|---|---|
| `choose_action(3, True, True)` | | | |

## Step 2: Explain

For each round, write down the outcome. Together, you and your partner can write a `#comment` on which lines ran and why that was the result that was returned.

## Step 3: Correct

Now it is time to correct the code. Write an `if` / `elif` / `else` chain and reorder the branches so that darkness will win. After you are done, run the file again and fix anything that breaks if needed.

## Step 4: And vs. or

**Part a.** `can_fight` uses `and`. Fill in the first column by guessing, then check by calling it in Python. After you are done with this step, change `and` to `or` and fill in the last column.

| is_dark | has_sword | with `and` | with `or` |
|---|---|---|---|
| True | True | | |
| True | False | | |
| False | True | | |
| False | False | | |

Write a `#comment` about what this edit changed about the game by changing `and` to `or`. Then please change `or` back to `and`.

**Part b.** Write `is_safe(has_shelter, has_sword)` so it follows the rule that the player is safe if they obtain a sword or a shelter.

## Step 5: Win

Run the file until it prints `You survived until dawn!` Correct any breaks if the code doesn't run fully, and try running the code again.

