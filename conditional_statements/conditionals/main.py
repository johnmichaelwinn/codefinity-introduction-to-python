# Input variables
product_type = "Dairy"  
day_of_week = "Wednesday"
# apply conditional statments
# Monday
if product_type == "Fruits" and day_of_week == "Monday":
    print("10% discount on Fruits today!")
# tuesday
elif product_type == "Vegetables" and day_of_week == "Tuesday":
    print("15% discount on Vegetables today!")
# Wednesday
elif product_type == "Dairy" and day_of_week == "Wednesday":
    print("20% discount on Dairy today!")
# other products
elif product_type == "Other":
    print("No discount available.")
#otherwise
else:
    print("No special discounts today.")