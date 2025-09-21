import os
import random
from faker import Faker
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Initialize
fake = Faker()
random.seed(42)
np.random.seed(42)

# Output folder
os.makedirs("data/raw", exist_ok=True)

# -------------------------
# 1. Customers Dataset
# -------------------------
num_customers = 800  # 500–1000
customer_ids = range(1, num_customers + 1)

customers = []
for cid in customer_ids:
    customers.append({
        "customer_id": cid,
        "name": fake.name(),
        "age": random.randint(18, 70),
        "gender": random.choice(["Male", "Female", "Other"]),
        "location": fake.city(),
        "signup_date": fake.date_between(start_date="-5y", end_date="today")
    })

customers_df = pd.DataFrame(customers)
customers_df.to_csv("data/raw/customers.csv", index=False)

# -------------------------
# 2. Products Dataset
# -------------------------
categories = {
    "Fashion": ["Shirt", "Jeans", "Jacket", "Shoes", "Watch"],
    "Electronics": ["Phone", "Laptop", "Headphones", "Tablet", "Camera"],
    "Home": ["Mixer", "Sofa", "Chair", "Bed", "Lamp"],
    "Grocery": ["Rice", "Milk", "Eggs", "Bread", "Oil"]
}

num_products = 250  # 200–500
product_ids = range(1, num_products + 1)

products = []
for pid in product_ids:
    category = random.choice(list(categories.keys()))
    product_name = f"{random.choice(categories[category])} {fake.word().title()}"
    price = round(random.uniform(5, 2000), 2)
    products.append({
        "product_id": pid,
        "category": category,
        "product_name": product_name,
        "price": price
    })

products_df = pd.DataFrame(products)
products_df.to_csv("data/raw/products.csv", index=False)

# -------------------------
# 3. Orders Dataset
# -------------------------
num_orders = 20000  # 5,000–20,000
order_ids = range(1, num_orders + 1)

orders = []
for oid in order_ids:
    customer_id = random.choice(customer_ids)
    product = products_df.sample(1).iloc[0]
    product_id = product["product_id"]
    price = product["price"]
    order_date = fake.date_between(start_date="-3y", end_date="today")
    quantity = np.random.randint(1, 5)
    total_amount = round(price * quantity, 2)
    orders.append({
        "order_id": oid,
        "customer_id": customer_id,
        "product_id": product_id,
        "order_date": order_date,
        "quantity": quantity,
        "total_amount": total_amount
    })

orders_df = pd.DataFrame(orders)
orders_df.to_csv("data/raw/orders.csv", index=False)

print("✅ Synthetic dataset generated: customers.csv, products.csv, orders.csv in data/raw/")
