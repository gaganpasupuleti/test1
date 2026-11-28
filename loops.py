# ============================================================
# PYTHON BASICS FOR DATA ANALYTICS
# TOPIC: LOOPS
# ============================================================


# ============================================================
# 1. WHAT IS A LOOP?
# ============================================================

# A loop is used to repeat a block of code.
#
# Instead of writing the same code many times,
# we can use loops.
#
# Main loops in Python:
#
# 1. for loop
# 2. while loop


# ============================================================
# 2. BASIC FOR LOOP
# ============================================================

sales = [10000, 15000, 20000, 25000]

for value in sales:
    print(value)


# Output:
# 10000
# 15000
# 20000
# 25000

x = [1, 1, 2, 3, 5, 8, 13] # list

y = {1, 1, 2, 3, 5, 8, 13} # set



for z in y:
    print(z)
# ============================================================
# 3. LOOP THROUGH CUSTOMER NAMES
# ============================================================

customers = ["Ravi", "Kavya", "Priya", "Arun"]

for customer in customers:
    print(customer)


# ============================================================
# 4. LOOP THROUGH CITIES
# ============================================================

cities = ["Hyderabad", "Chennai", "Bangalore"]
print(cities)
for city in cities:
    print(city)
  


# ============================================================
# 5. FOR LOOP WITH CONDITION
# ============================================================

sales = [12000, 25000, 8000, 35000, 15000]

for value in sales:

    if value >= 20000:
        print(value)


# Output:
# 25000
# 35000


# This is useful for finding high sales values.


# ============================================================
# 6. CALCULATING TOTAL USING LOOP
# ============================================================

sales = [10000, 15000, 20000, 25000]

total = 100

for value in sales:
    total = total + value


print("Total Sales:", total)


# Output:
# Total Sales: 70000


# ============================================================
# 7. COUNTING VALUES USING LOOP
# ============================================================

sales = [12000, 25000, 8000, 35000, 22000]

count = 0

for value in sales:

    if value >= 20000:
        count = count + 1


print("High Sales Count:", count)


# Output:
# High Sales Count: 3


# ============================================================
# 8. USING RANGE()
# ============================================================

# range() generates a sequence of numbers.


for number in range(5):
    print(number)


# Output:
# 0
# 1
# 2
# 3
# 4


# ------------------------------------------------------------
# range(start, stop)
# ------------------------------------------------------------

for number in range(1, 6):
    print(number)


# Output:
# 1
# 2
# 3
# 4
# 5


# ============================================================
# 9. BREAK
# ============================================================

# break is used to stop a loop.


sales = [10000, 15000, 50000, 20000, 30000]

for value in sales:

    if value == 50000:
        print("Target Found")
        break

    print(value)


# The loop stops when 50000 is found.


# ============================================================
# 10. CONTINUE
# ============================================================

# continue skips the current iteration
# and moves to the next value.


sales = [10000, 0, 15000, 0, 25000]

for value in sales:

    if value == 0:
        continue

    print(value)


# Output:
# 10000
# 15000
# 25000


# ============================================================
# 11. WHILE LOOP
# ============================================================

# while repeats code as long as
# the condition remains True.


count = 1

while count <= 5:

    print(count)

    count = count + 1


# Output:
# 1
# 2
# 3
# 4
# 5


# ============================================================
# 12. LOOP THROUGH DICTIONARY
# ============================================================

sales = {
    "Laptop": 120000,
    "Mobile": 85000,
    "Tablet": 45000
}


for product, revenue in sales.items():

    print(product, revenue)


# Output:
#
# Laptop 120000
# Mobile 85000
# Tablet 45000


# ============================================================
# 13. REAL DATA ANALYTICS EXAMPLE
# ============================================================

sales = [12000, 18000, 9000, 25000, 30000]


total_sales = 0
high_sales_count = 0


for value in sales:

    total_sales = total_sales + value

    if value >= 20000:
        high_sales_count = high_sales_count + 1


average_sales = total_sales / len(sales)


print("Total Sales:", total_sales)
print("Average Sales:", average_sales)
print("High Sales Count:", high_sales_count)


# ============================================================
# QUICK SUMMARY
# ============================================================

# for loop
# --------
# Used to go through a collection of values.


# while loop
# ----------
# Runs while a condition is True.


# range()
# -------
# Generates numbers.


# break
# -----
# Stops the loop.


# continue
# --------
# Skips the current iteration.


# ============================================================
# LOOPS IN DATA ANALYTICS
# ============================================================

# Mainly used for:
#
# Processing multiple records
# Checking sales values
# Counting records
# Calculating totals
# Applying conditions
# Processing customers
# Processing products
# Iterating through datasets