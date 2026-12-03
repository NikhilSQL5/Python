"""
WHAT THIS FILE DOES:
Covers Lists, Tuples, Sets, and Dictionaries using E-Commerce business
examples. The for-loop syntax shown here is only a short preview -
Module 7 covers loops in full detail.
"""

# -----------------------------------------------------------------
# Lists - create, access, update, delete
# -----------------------------------------------------------------
order_totals = [7458.30, 4599.00, 1250.50, 4599.00]
print(order_totals)

cities = ["Mumbai", "Delhi", "Bengaluru", "Chennai"]
print(cities[0])     # Mumbai
print(cities[-1])    # Chennai
print(cities[1:3])   # ['Delhi', 'Bengaluru']

cities[0] = "Pune"          # update
cities.append("Kolkata")    # add to the end
print(cities)

cities.remove("Delhi")      # remove by value
print(cities)

# Expected Output:
# [7458.3, 4599.0, 1250.5, 4599.0]
# Mumbai
# Chennai
# ['Delhi', 'Bengaluru']
# ['Pune', 'Delhi', 'Bengaluru', 'Chennai', 'Kolkata']
# ['Pune', 'Bengaluru', 'Chennai', 'Kolkata']

# -----------------------------------------------------------------
# Tuples - fixed records
# -----------------------------------------------------------------
product_record = ("Wireless Earbuds", 3890.65, 1)   # (name, price, category_id)
print(product_record[0])   # Wireless Earbuds
print(product_record[1])   # 3890.65

# The line below would raise a TypeError if uncommented, because
# tuples cannot be changed after creation:
# product_record[0] = "New Name"

# -----------------------------------------------------------------
# Sets - unique values and set operations
# -----------------------------------------------------------------
order_cities = ["Mumbai", "Delhi", "Mumbai", "Chennai", "Delhi"]
unique_cities = set(order_cities)
print(unique_cities)   # duplicates removed, order not guaranteed

vip_customers = {"Kavya", "Rohan", "Priya"}
returning_customers = {"Rohan", "Priya", "Ananya"}

print(vip_customers & returning_customers)   # intersection
print(vip_customers | returning_customers)   # union
print(vip_customers - returning_customers)   # difference


print(vip_customers & returning_customers)   # intersection
print(vip_customers | returning_customers)   # union
print(vip_customers - returning_customers)   # difference
