"""
Generate a realistic artificial sales dataset for testing the Data Q&A app.
Creates retail sales data with realistic patterns, seasonality, and relationships.
"""
import csv
import random
from datetime import datetime, timedelta

random.seed(42)

# Configuration
NUM_ROWS = 1000
START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

# Product catalog
PRODUCTS = [
    # (name, category, base_price, cost_ratio)
    ("Wireless Headphones", "Electronics", 149.99, 0.55),
    ("Smart Watch", "Electronics", 249.99, 0.50),
    ("Laptop Stand", "Accessories", 45.99, 0.40),
    ("USB-C Cable", "Accessories", 12.99, 0.30),
    ("Bluetooth Speaker", "Electronics", 89.99, 0.50),
    ("Ergonomic Mouse", "Accessories", 35.99, 0.35),
    ("Mechanical Keyboard", "Electronics", 129.99, 0.50),
    ("Monitor 27-inch", "Electronics", 329.99, 0.60),
    ("Desk Organizer", "Office", 28.99, 0.35),
    ("Notebook Set", "Office", 18.99, 0.25),
    ("Standing Desk Mat", "Office", 49.99, 0.40),
    ("Coffee Mug", "Home", 14.99, 0.25),
    ("Water Bottle", "Home", 24.99, 0.30),
    ("Yoga Mat", "Fitness", 39.99, 0.40),
    ("Resistance Bands", "Fitness", 19.99, 0.30),
    ("Dumbbells Set", "Fitness", 79.99, 0.45),
    ("Running Shoes", "Fitness", 119.99, 0.55),
    ("Backpack", "Accessories", 59.99, 0.40),
    ("Desk Lamp", "Office", 42.99, 0.40),
    ("Webcam HD", "Electronics", 79.99, 0.45),
]

REGIONS = ["North America", "Europe", "Asia Pacific", "Latin America", "Middle East"]
REGION_WEIGHTS = [0.40, 0.25, 0.20, 0.10, 0.05]

CHANNELS = ["Online", "Retail Store", "Mobile App", "Partner"]
CHANNEL_WEIGHTS = [0.50, 0.25, 0.20, 0.05]

CUSTOMER_SEGMENTS = ["Consumer", "Business", "Enterprise"]
SEGMENT_WEIGHTS = [0.60, 0.30, 0.10]

PAYMENT_METHODS = ["Credit Card", "Debit Card", "PayPal", "Bank Transfer", "Apple Pay"]
PAYMENT_WEIGHTS = [0.45, 0.25, 0.15, 0.10, 0.05]

SALES_REPS = [
    "Sarah Johnson", "Michael Chen", "Emily Rodriguez", "David Kim",
    "Jessica Martinez", "Christopher Lee", "Amanda Patel", "Robert Wilson",
    "Nicole Thompson", "James Anderson", "Rachel Green", "Daniel Brown"
]


def weighted_choice(options, weights):
    return random.choices(options, weights=weights, k=1)[0]


def get_seasonality_multiplier(date):
    """Add seasonal patterns - holiday spike in Nov/Dec, summer dip."""
    month = date.month
    if month in [11, 12]:
        return random.uniform(1.3, 1.8)  # Holiday boost
    elif month in [6, 7, 8]:
        return random.uniform(0.8, 1.0)  # Summer dip
    elif month == 1:
        return random.uniform(0.7, 0.9)  # Post-holiday
    else:
        return random.uniform(0.9, 1.1)


def get_discount(segment, quantity):
    """Calculate realistic discount based on segment and quantity."""
    base_discount = 0
    if segment == "Enterprise":
        base_discount = random.uniform(0.10, 0.25)
    elif segment == "Business":
        base_discount = random.uniform(0.05, 0.15)
    else:
        base_discount = random.uniform(0, 0.10) if random.random() < 0.3 else 0

    # Volume discount
    if quantity >= 10:
        base_discount += 0.05
    elif quantity >= 5:
        base_discount += 0.02

    return min(base_discount, 0.35)


# Generate rows
rows = []
order_id_counter = 10001

for _ in range(NUM_ROWS):
    # Random date within range
    days_range = (END_DATE - START_DATE).days
    random_days = random.randint(0, days_range)
    order_date = START_DATE + timedelta(days=random_days)

    product_name, category, base_price, cost_ratio = random.choice(PRODUCTS)
    region = weighted_choice(REGIONS, REGION_WEIGHTS)
    channel = weighted_choice(CHANNELS, CHANNEL_WEIGHTS)
    segment = weighted_choice(CUSTOMER_SEGMENTS, SEGMENT_WEIGHTS)
    payment = weighted_choice(PAYMENT_METHODS, PAYMENT_WEIGHTS)
    rep = random.choice(SALES_REPS)

    # Quantity depends on segment
    if segment == "Enterprise":
        quantity = random.randint(5, 50)
    elif segment == "Business":
        quantity = random.randint(1, 15)
    else:
        quantity = random.randint(1, 5)

    # Apply seasonality to likelihood (already baked in by volume here)
    seasonality = get_seasonality_multiplier(order_date)

    discount_rate = get_discount(segment, quantity)
    unit_price = round(base_price * (1 + random.uniform(-0.02, 0.02)), 2)
    gross_amount = round(unit_price * quantity, 2)
    discount_amount = round(gross_amount * discount_rate, 2)
    net_amount = round(gross_amount - discount_amount, 2)
    cost = round(unit_price * cost_ratio * quantity, 2)
    profit = round(net_amount - cost, 2)

    # Customer satisfaction (correlated with discount and segment)
    satisfaction_base = 3.5 + (discount_rate * 2) + (0.3 if segment == "Enterprise" else 0)
    satisfaction = min(5.0, max(1.0, round(satisfaction_base + random.uniform(-1.0, 1.0), 1)))

    # Shipping days
    if channel == "Online":
        shipping_days = random.randint(2, 7)
    elif channel == "Mobile App":
        shipping_days = random.randint(2, 5)
    elif channel == "Partner":
        shipping_days = random.randint(5, 14)
    else:
        shipping_days = 0  # In-store, immediate

    # Returns (about 8% rate, higher for electronics)
    return_prob = 0.12 if category == "Electronics" else 0.06
    returned = "Yes" if random.random() < return_prob else "No"

    rows.append({
        "OrderID": f"ORD-{order_id_counter}",
        "OrderDate": order_date.strftime("%Y-%m-%d"),
        "Product": product_name,
        "Category": category,
        "Quantity": quantity,
        "UnitPrice": unit_price,
        "GrossAmount": gross_amount,
        "DiscountRate": round(discount_rate * 100, 2),
        "DiscountAmount": discount_amount,
        "NetAmount": net_amount,
        "Cost": cost,
        "Profit": profit,
        "Region": region,
        "Channel": channel,
        "CustomerSegment": segment,
        "PaymentMethod": payment,
        "SalesRep": rep,
        "CustomerSatisfaction": satisfaction,
        "ShippingDays": shipping_days,
        "Returned": returned,
    })
    order_id_counter += 1

# Sort by date
rows.sort(key=lambda r: r["OrderDate"])

# Write CSV
output_path = "/home/claude/data-qa-app/sample_sales_data.csv"
with open(output_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} rows -> {output_path}")
print(f"Date range: {rows[0]['OrderDate']} to {rows[-1]['OrderDate']}")
print(f"Columns: {list(rows[0].keys())}")

# Quick stats
total_revenue = sum(r["NetAmount"] for r in rows)
total_profit = sum(r["Profit"] for r in rows)
print(f"Total revenue: ${total_revenue:,.2f}")
print(f"Total profit: ${total_profit:,.2f}")
print(f"Unique products: {len(set(r['Product'] for r in rows))}")
print(f"Unique regions: {len(set(r['Region'] for r in rows))}")
