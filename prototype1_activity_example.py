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
# Large order: 5
# Large order: 8
# Total large orders: 2

# 2. How many times is the condition (order >= 4) evaluated?
# 5 times. It is checked once for every item in the list.

# 3. What determenes that number?
# How many items are in the list.

# 4. Explain how putting the if statement inside the loop changes how the program runs, compared to an if outside the loop.
# Inside the loop, the if is checked every time the loop repeats, so each order gets its own check. Outside the loop, it would only be checked once.

# 5. Change the condition so that only orders of 2 pizzas or less are counted. Write the new line and predict the new output.
# New line: if order <= 2:
# New output:
# Large order: 2
# Large order: 1
# Total large orders: 2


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
# Even slices left: 8
# Even slices left: 2
# Rounds: 3

# 2. What determines whether the while loop keeps going or stops?
# The condition (slices > 0). The loop keeps going while it is True and stops when it becomes False.

# 3. How does the line "slices = slices - 3" affect the loop's termination?
# It makes slices smaller each time (8, 5, 2, -1). When slices is no longer greater than 0, the loop stops.

# 4. What would happen if it were removed?
# slices would stay at 8 forever, so the loop would never stop.

# 5. This version is incorrect, explain why it's endless and then fix it.

slices = 8

while slices > 0:
    if slices % 2 == 0:
        print("Even slices left:", slices)
        slices = slices - 3

# 6. Why is it an infinite loop?
# The line slices = slices - 3 is inside the if. Once slices becomes 5 (odd), the if is False, so slices never changes again and the loop never stops.

# 7. Fixed code (rewrite the loop below):
slices = 8

while slices > 0:
    if slices % 2 == 0:
        print("Even slices left:", slices)
    slices = slices - 3
