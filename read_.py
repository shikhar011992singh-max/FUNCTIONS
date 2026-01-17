def calculate_bill(cups, price_per_cup):
      return cups * price_per_cup
      
my_bill = calculate_bill(1,2)
print(my_bill)

print("order for table 1:",calculate_bill(1,5))