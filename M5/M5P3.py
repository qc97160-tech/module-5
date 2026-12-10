
books = int(input("Enter the number of books: "))
cost = float(input("Enter the cost per book: "))


order_total = books * cost

if order_total > 50:
    shipping = 0
else:
    shipping = 25

print(f"Order total: ${order_total:.2f}")
print(f"Shipping charge: ${shipping:.2f}")
