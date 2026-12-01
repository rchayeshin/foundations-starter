# In clas activity: conditionals and loops

# part 1: Predict the outcome of a for loop

# Don't run the code yet

orders = [2, 5, 1, 8, 3]
large_orders = 0

for order in orders:
    if order >= 4:
        print("Large order:", order)
        large_orders += 1

print("Total large orders:", large_orders)

# 1. Predic the output and write each printed line.
# TODO:
#
#
#

# 2. How many times is the condition (order >= 4) evaluated?
# TODO:

# 3. What determenes that number?
# TODO:

# 4. Explain how putting the if statement inside the loop changes how the program runs, compared to an if outside the loop.
# TODO:

# 5. Change the condition so that only orders of 2 pizzas or less are counted. Write the new line and predict the new output.
# TODO:


# Part 2: Termination of a while loop

# Don't run the code yet.

slices = 8
rounds = 0

while slices > 0:
    if slices % 2 == 0:
        print("Even slices left:", slices)
    slices = slices - 3
    rounds = rounds + 1

print("Rounds:", rounds)

# 1. Predict the output and write each printed line:
# TODO:
#
#
#

# 2. What determines whether the while loop keeps going or stops?
# TODO:

# 3. How does the line "slices = slices - 3" affect the loop's termination?
# TODO:

# 4. What would happen if it were removed?
# TODO:

# 5. This version is incorrect, explain why it's endless and then fix it.

slices = 8

while slices > 0:
    if slices % 2 == 0:
        print("Even slices left:", slices)
        slices = slices - 3

# 6. Why is it an infinite loop?
# TODO:

# 7. Fixed code (rewrite the loop below):
# TODO:
