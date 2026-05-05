products=[
    {"name":"laptop","price":7000},
    {"name":"mobile","price":2000},
    {"name":"headphones","price":3400},
    {"name":"pencil","price":500},
    {"name":"pen","price":8000}
]

#Define range
min_price=int(input("Enter min price"))
max_price=int(input("Enter max price"))

#Filtered products
filtered=[p for p in products if min_price <= p["price"] <= max_price]

#Sort by price(ascending)
sortedproducts=sorted(filtered, key=lambda x:x["price"])
#Display result
for p in sortedproducts:
    print(p["name"], "-",p["price"])
