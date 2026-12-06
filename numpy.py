import numpy as a

print("SHOP SALES ANALYZER")
print("-------------------")

amount_sold = a.array([120, 85, 60, 150, 200])

print(f"Rice: {amount_sold[0]} Sugar: {amount_sold[1]} Milk: {amount_sold[2]} Bread: {amount_sold[3]} Eggs: {amount_sold[4]}")

s = a.sum(amount_sold)
h = a.max(amount_sold)
l = a.min(amount_sold)
m = a.mean(amount_sold)

print(f"the total sales: {s}\nproduct with highest sale: {h}\nproduct with lowest sale: {l}\nproduct with average sale: {m}")

changes = amount_sold + 3

print("After adding today's sales")

updating = changes

print(f"Rice: {updating[0]} Sugar: {updating[1]} Milk: {updating[2]} Bread: {updating[3]} Eggs: {updating[4]}")