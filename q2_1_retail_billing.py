# Name: Satvik
# Roll Number: RU-25-11301
# Unit: 2 (Collections, Modules & Functions)
# Question Number: 2.1 - Modular Retail Inventory & Billing System

import datetime
import math

import billing_utils as bu

# code: {name, price, stock, category}
inventory = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 100, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 120.0, "stock": 50, "category": "Stationery"},
    "P201": {"name": "Rice 5kg", "price": 350.0, "stock": 30, "category": "Grocery"},
    "P202": {"name": "Olive Oil", "price": 650.0, "stock": 15, "category": "Grocery"},
    "P301": {"name": "Headphones", "price": 1499.0, "stock": 10, "category": "Electronics"},
    "P302": {"name": "Power Bank", "price": 1099.0, "stock": 12, "category": "Electronics"},
}

PROMO_CATEGORIES = {"Electronics", "Grocery"}   # categories on promotion
PROMO_EXTRA_DISCOUNT = 0.02

cart = []   # list of (code, qty)


def show_inventory():
    print(f"\n{'Code':<7}{'Name':<14}{'Category':<13}{'Price':>9}{'Stock':>7}")
    for code, item in inventory.items():
        print(f"{code:<7}{item['name']:<14}{item['category']:<13}{item['price']:>9.2f}{item['stock']:>7}")


def add_to_cart():
    code = input("Product code: ").strip().upper()
    if code not in inventory:
        print("  Unknown product code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"  Invalid quantity (available: {inventory[code]['stock']}).")
        return
    cart.append((code, qty))
    inventory[code]["stock"] -= qty
    print(f"  Added {qty} x {inventory[code]['name']}.")


def checkout():
    if not cart:
        print("  Cart is empty.")
        return
    subtotal = sum(inventory[c]["price"] * q for c, q in cart)
    purchased_categories = {inventory[c]["category"] for c, _ in cart}   # set of unique categories
    promo_hit = purchased_categories & PROMO_CATEGORIES                  # set intersection
    not_promo = purchased_categories - PROMO_CATEGORIES                  # set difference
    bonus = PROMO_EXTRA_DISCOUNT if promo_hit else 0.0
    discount, taxable, gst, total = bu.compute_totals(subtotal, bonus)

    now = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    print("\n" + "=" * 52)
    print(f"{'INVOICE':^52}")
    print(f"Date/Time: {now}")
    print("-" * 52)
    print(f"{'Item':<16}{'Qty':>5}{'Rate':>10}{'Amount':>12}")
    for code, qty in cart:
        it = inventory[code]
        print(f"{it['name']:<16}{qty:>5}{it['price']:>10.2f}{it['price'] * qty:>12.2f}")
    print("-" * 52)
    print(f"{'Subtotal':<38}{subtotal:>12.2f}")
    print(f"{'Discount':<38}{-discount:>12.2f}")
    print(f"{'Taxable value':<38}{taxable:>12.2f}")
    print(f"{'GST @ 18%':<38}{gst:>12.2f}")
    print(f"{'GRAND TOTAL':<38}{total:>12.2f}")
    print("-" * 52)
    print("Categories purchased :", ", ".join(sorted(purchased_categories)))
    print("Promotional categories:", ", ".join(sorted(promo_hit)) or "none")
    print("Non-promotional      :", ", ".join(sorted(not_promo)) or "none")
    print(f"(sqrt of grand total for demo of math module: {math.sqrt(total):.2f})")
    print("=" * 52)
    cart.clear()


def main():
    while True:
        print("\n1. Show inventory  2. Add to cart  3. Checkout  0. Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            show_inventory()
        elif ch == "2":
            add_to_cart()
        elif ch == "3":
            checkout()
        elif ch == "0":
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
