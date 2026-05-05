products=[
    {"name":"Laptop","price":70000},
    {"name":"mobile","price":30000},
    {"name":"tablet","price":50000},
    {"name":"TV","price":40000}
]

min_price=int(input("enter the min price"))
max_price=int(input("enter the max price"))

#filtered products
filtered = [p for p in products if min_price <= p["price"] <= max_price]

#sort by price
sorted_products = sorted(filtered, key=lambda x: x["price"])

for p in sorted_products:
    print(p["name"], "-",p["price"])