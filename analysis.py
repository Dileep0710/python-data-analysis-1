# Import the csv module so Python can read CSV files
import csv

# Import defaultdict from collections
# This helps us store totals by category without manually creating each category first
from collections import defaultdict


# Store the CSV file name in a variable
file_name = "sample_data.csv"

# This will store the total of all Amount values
total_amount = 0

# This will store totals for each category
# Example later:
# Food -> 70
# Travel -> 60
# Shopping -> 100
category_totals = defaultdict(float)

# This will count how many rows of data we read
row_count = 0


# Open the CSV file
# mode="r" means read mode
# newline="" is recommended when reading CSV files
# encoding="utf-8" helps Python read text correctly
with open(file_name, mode="r", newline="", encoding="latin-1") as file:

    # DictReader reads each row like a dictionary
    # Example row:
    # {"Date": "2026-04-01", "Category": "Food", "Amount": "25"}
    reader = csv.DictReader(file)
    print(reader.fieldnames)

    # Loop through each row in the CSV file one by one
    for row in reader:

        # Convert Amount from text to a number
        # CSV values are read as strings, so we convert to float
        amount = float(row["Amount"])

        # Get the Category value from the current row
        category = row["Category"]

        # Add this row's amount to the overall total
        total_amount += amount

        # Add this row's amount to that category's total
        category_totals[category] += amount

        # Increase row count by 1
        row_count += 1


# Print a title
print("Data Analysis Project")
print("---------------------")

# Print total number of rows
print(f"Total rows: {row_count}")

# Print total amount with 2 decimal places
print(f"Total amount: ${total_amount:.2f}")

# Print a blank line and heading
print("\nCategory totals:")

# Loop through category totals and print each one
for category, total in category_totals.items():
    print(f"{category}: ${total:.2f}")

# Find which category has the highest total
highest_category = max(category_totals, key=category_totals.get)

# Print the top category and its amount
print(f"\nTop category: {highest_category} (${category_totals[highest_category]:.2f})")
# Calculate average amount
average = total_amount / row_count
print(f"\nAverage amount: ${average:.2f}")