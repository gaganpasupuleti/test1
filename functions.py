# ============================================================
# PYTHON BASICS FOR DATA ANALYTICS
# TOPIC: FUNCTIONS
# ============================================================


# ============================================================
# 1. WHAT IS A FUNCTION?
# ============================================================

# A function is a reusable block of code.
#
# Instead of writing the same calculation again and again,
# we can create a function and reuse it.
#
# Functions are created using:
#
# def


# ============================================================
# 2. BASIC FUNCTION
# ============================================================

def welcome():
    print("Welcome to Data Analytics")


# Calling the function

welcome()


# Output:
# Welcome to Data Analytics


# ============================================================
# 3. FUNCTION WITH PARAMETER
# ============================================================

# A parameter receives data into the function.


def show_sales(sales):
    print("Sales:", sales)


show_sales(50000)
show_sales(75000)
show_sales(100000)


# ============================================================
# 4. FUNCTION WITH MULTIPLE PARAMETERS
# ============================================================

def show_product(product, sales):

    print("Product:", product)
    print("Sales:", sales)


show_product("Laptop", 85000)


# ============================================================
# 5. FUNCTION WITH RETURN
# ============================================================

# return sends a result back from the function.


def calculate_sales(price, quantity):

    total = price * quantity

    return total


result = calculate_sales(5000, 4)

print("Total Sales:", result)


# Output:
# Total Sales: 20000


# ============================================================
# 6. PROFIT CALCULATION
# ============================================================

def calculate_profit(revenue, expenses):

    profit = revenue - expenses

    return profit


profit = calculate_profit(100000, 65000)

print("Profit:", profit)


# Output:
# Profit: 35000


# ============================================================
# 7. AVERAGE CALCULATION
# ============================================================

def calculate_average(values):

    total = sum(values)

    average = total / len(values)

    return average


sales = [10000, 15000, 20000, 25000]

average_sales = calculate_average(sales)

print("Average Sales:", average_sales)


# ============================================================
# 8. FUNCTION WITH IF CONDITION
# ============================================================

def check_target(sales, target):

    if sales >= target:
        return "Target Achieved"

    else:
        return "Target Not Achieved"


result = check_target(85000, 75000)

print(result)


# Output:
# Target Achieved


# ============================================================
# 9. CUSTOMER CLASSIFICATION FUNCTION
# ============================================================

def customer_category(amount):

    if amount >= 100000:
        return "Platinum"

    elif amount >= 50000:
        return "Gold"

    elif amount >= 25000:
        return "Silver"

    else:
        return "Regular"


customer1 = customer_category(120000)
customer2 = customer_category(60000)
customer3 = customer_category(15000)


print(customer1)
print(customer2)
print(customer3)


# Output:
# Platinum
# Gold
# Regular


# ============================================================
# 10. DEFAULT PARAMETER
# ============================================================

# A parameter can have a default value.


def calculate_bonus(salary, bonus_percentage=10):

    bonus = salary * bonus_percentage / 100

    return bonus


print(calculate_bonus(50000))

# Uses default 10%


print(calculate_bonus(50000, 20))

# Uses 20%


# ============================================================
# 11. FUNCTION USING LIST
# ============================================================

def sales_summary(sales):

    total = sum(sales)
    highest = max(sales)
    lowest = min(sales)
    average = total / len(sales)

    print("Total:", total)
    print("Highest:", highest)
    print("Lowest:", lowest)
    print("Average:", average)


daily_sales = [
    12000,
    18000,
    9000,
    25000,
    30000
]


sales_summary(daily_sales)


# ============================================================
# 12. FUNCTION + LOOP + CONDITION
# ============================================================

def find_high_sales(sales, limit):

    high_sales = []

    for value in sales:

        if value >= limit:
            high_sales.append(value)

    return high_sales


sales = [
    12000,
    35000,
    18000,
    50000,
    9000,
    42000
]


result = find_high_sales(sales, 30000)

print("High Sales:", result)


# Output:
# High Sales: [35000, 50000, 42000]


# ============================================================
# 13. REAL DATA ANALYTICS FUNCTION
# ============================================================

def analyze_sales(sales):

    total = sum(sales)
    average = total / len(sales)
    highest = max(sales)
    lowest = min(sales)

    print("----- SALES REPORT -----")
    print("Total Sales:", total)
    print("Average Sales:", average)
    print("Highest Sales:", highest)
    print("Lowest Sales:", lowest)


monthly_sales = [
    45000,
    55000,
    62000,
    48000,
    70000
]


analyze_sales(monthly_sales)


# ============================================================
# QUICK SUMMARY
# ============================================================

# def
# ---
# Used to create a function.


# parameter
# ---------
# Variable that receives data into a function.


# argument
# --------
# Actual value passed to a function.


# return
# ------
# Sends a result back from a function.


# Example:
#
# def calculate_profit(revenue, cost):
#     return revenue - cost
#
#
# revenue and cost = PARAMETERS
#
# calculate_profit(100000, 60000)
#
# 100000 and 60000 = ARGUMENTS


# ============================================================
# FUNCTIONS IN DATA ANALYTICS
# ============================================================

# Functions are mainly useful for:
#
# Repeating calculations
# Calculating KPIs
# Calculating averages
# Calculating profit
# Customer classification
# Data cleaning
# Creating reusable analysis
# Automating repetitive tasks


# ============================================================
# EASY WAY TO REMEMBER
# ============================================================

# CONDITION:
#
# "Should I do this?"
#
# if sales > 50000:
#     print("High Sales")


# LOOP:
#
# "Do this for every value."
#
# for sale in sales:
#     print(sale)


# FUNCTION:
#
# "Create this once and reuse it."
#
# def calculate_profit(revenue, cost):
#     return revenue - cost


# ============================================================
# DATA ANALYTICS FLOW
# ============================================================

# DATA
#   |
#   v
# LOOP through data
#   |
#   v
# CHECK conditions
#   |
#   v
# USE functions for calculations
#   |
#   v
# GET analytical results
# ============================================================