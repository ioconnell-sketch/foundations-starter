""" Survive the Night (example solution)

References: none. All code in this file was written by me.
"""

#Rules for the night, in order:
#  1. If it is dark, build shelter.
#  2. Otherwise, if health is below 5, eat bread.
#  3. Otherwise, if you have a sword, fight.
#  4. Otherwise, run.
def choose_action(health, is_dark, has_sword):
    """ Picks what the player does

    one if/elif/else chain, so only the first true branch runs
    darkness is checked first, so it beats everything else """
    if is_dark:
        action = "build shelter"
    elif health < 5:
        action = "eat bread"
    elif has_sword:
        action = "fight"
    else:
        action = "run"
    return action


#Rule: you can fight a night monster only when it is dark AND you have a sword.
def can_fight(is_dark, has_sword):
    """ Returns True if the player can fight a night monster

    and is only True when both sides are True """
    return is_dark and has_sword


#Rule: you are safe if you have a sword OR a shelter.
def is_safe(has_shelter, has_sword):
    """ Returns True if the player is safe

    or is True when at least one side is True """
    return has_shelter or has_sword


#DO NOT MODIFY ANYTHING BELOW THIS LINE:
#_______________________________________

def check_call(health, is_dark, has_sword, expected):
    """ Calls choose_action, prints what it returned, and compares it to expected

    returns True if the result matches expected, otherwise False """
    result = choose_action(health, is_dark, has_sword)
    print(f"choose_action({health}, {is_dark}, {has_sword}) returns {result}")
    if result == expected:
        return True
    print("   That is not the right choice for the night.")
    return False


def check_safe(has_shelter, has_sword, expected):
    """ Calls is_safe, prints what it returned, and compares it to expected

    returns True if the result matches expected, otherwise False """
    result = is_safe(has_shelter, has_sword)
    print(f"is_safe({has_shelter}, {has_sword}) returns {result}")
    if result == expected:
        return True
    print("   That is not the right answer for the rule.")
    return False


def check_survival():
    """ Runs every check and prints if you survived until dawn

    you only survive if all the checks come back True """
    ok1 = check_call(3, True, True, "build shelter")
    ok2 = check_call(10, True, True, "build shelter")
    ok3 = check_call(3, False, True, "eat bread")
    ok4 = check_call(10, False, True, "fight")
    ok5 = check_call(10, False, False, "run")
    ok6 = check_safe(True, False, True)
    ok7 = check_safe(False, True, True)
    ok8 = check_safe(False, False, False)

    if ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and ok7 and ok8:
        print("\nYou survived until dawn!")
    else:
        print("\nThe night got you. Fix your code and try again.")


if __name__ == "__main__":
    check_survival()

