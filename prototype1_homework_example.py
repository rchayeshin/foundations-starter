# Riley Chaye-Shin FP protoype 1



# 1. Calculate ingredient amounts
def scale_ingredient(amount_per_pizza, num_pizzas) :
    
    """Calculate how much of an ingredient is needed for num of pizzas
    
    Parameters:
        amount_per_pizza: ampount of ingredient used for one pizza
        num_pizzas: num of pizzas
    
    Returns:
        Total amount of ingredients needed"""

# Multiply ingredient amount for one pizza by num pizzas    
    return amount_per_pizza * num_pizzas



# 2. Calculate order total
def calculate_total(price_per_pizza, num_pizzas) :
       
    """Calculate total cost of order
    
    Parameters:
        price_per_pizza: price of one pizza
        num_pizzas: num of pizzas in order
    
    Returns:
        Total order cost"""
        
# Multiply price of one pizza by num pizzas in order
    return price_per_pizza * num_pizzas    



# 3. Split total cost
def split_bill(total_cost, num_people) :
        
    """Calculate how much each person owes when the bill is split evenly
    
    Parameters:
        total_cost: total cost of bill
        num_peeople: num of people splitting bill
        
    Returns:
        Amount owed by each person"""
        
# Divide total cost evenly between people
    return total_cost / num_people



# 4. Test functions with different set values
print("testing function: scale_ingredient")
print()
print("Dough for 3 pizzas (300g each):\nAmount needed:", scale_ingredient(300, 3), "g")
print()
print("Cheese for 3 pizzas (1.5 cups each):\nAmount needed:", scale_ingredient(1.5, 3), "cups")
print()
print("Sauce for 10 pizzas (.75 cups each):\nAmount needed:", scale_ingredient(.75, 10), "cups")
print()
print()
print()
print("testing function: calculate_total")
print()
print("1 pizza: $12.60\nPizzas ordered: 2\nTotal:", f"${calculate_total(12.60, 2):.2f}")
print()
print("1 pizza: $9.99\nPizzas ordered: 5\nTotal: $", calculate_total(9.99, 5))
print()
print("1 pizza: $15.00\nPizzas ordered: 1\nTotal: $", calculate_total(15.00, 1))
print()
print()
print()
print("testing function: split_bill")
print()
print("Order total: $25.20\nNumber of people: 6\nOwed per person:", f"$ {split_bill(25.20, 6):.2f}")
print()
print("Order total: $49.95\nNumber of people: 15\nOwed per person: $", split_bill(49.95, 15))
print()
print("Order total: $15.0\nNumber of people: 1\nOwed per person: $", split_bill(15, 1))


