"""Campus Cafe Order Desk: menu and user input."""

from cafe import CATEGORIES, Order
from storage import (append_order, load_menu, load_orders, save_menu,
                     write_report)


def show_menu(menu):
    for item in menu.values():
        print(item)


def take_order(menu):
    customer = input("Customer name: ").strip()
    if customer == "":
        print("Customer name cannot be empty.")
        return
    customer = customer.replace("|", "/")  # "|" would break orders.txt
    order = Order(len(load_orders()) + 1, customer)

    while True:
        code = input("Item code (or done): ").strip().upper()
        if code == "DONE":
            break
        if code not in menu:
            print("Unknown code.")
            continue
        try:
            quantity = int(input("Quantity: "))
        except ValueError:
            print("Enter a whole number.")
            continue
        if quantity < 1:
            print("Quantity must be at least 1.")
            continue
        item = menu[code]
        if order.add(item, quantity):
            print(f"Added: {quantity} x {item.name}")
        else:
            print(f"Not enough stock. Available: {item.stock}")

    if len(order.lines) == 0:
        print("Order cancelled (no items).")
        return
    print(order.receipt())
    append_order(order)
    save_menu(menu)


def show_history():
    orders = load_orders()
    if not orders:
        print("No orders yet.")
    for order_id, customer, items, total in orders:
        count = sum(items.values())
        print(f"{order_id} | {customer} | {count} items | {total:.2f} TRY")


def make_report(menu):
    orders = load_orders()
    revenue = 0
    sold = {}  # {code: quantity}
    by_category = {}  # {category: quantity}
    for category in CATEGORIES:
        by_category[category] = 0

    for order_id, customer, items, total in orders:
        revenue += total
        for code, quantity in items.items():
            sold[code] = sold.get(code, 0) + quantity
            if code in menu:
                by_category[menu[code].category] += quantity

    average = 0
    if orders:
        average = revenue / len(orders)

    best = "none"
    if sold:
        best_code = max(sold, key=sold.get)
        name = best_code
        if best_code in menu:
            name = menu[best_code].name
        best = f"{name} ({sold[best_code]})"

    low = []
    for item in menu.values():
        if item.stock < 5:
            low.append(f"{item.name} ({item.stock})")

    lines = [
        f"Orders: {len(orders)}",
        f"Revenue: {revenue:.2f} TRY",
        f"Average order: {average:.2f} TRY",
        f"Best seller: {best}",
        "Items sold by category:",
    ]
    for category, quantity in by_category.items():
        lines.append(f"  {category}: {quantity}")
    lines.append("Low stock: " + (", ".join(low) or "none"))

    for line in lines:
        print(line)
    write_report(lines)
    print("Report saved to data/report.txt")


def main():
    try:
        menu = load_menu()
    except FileNotFoundError:
        print("data/menu.txt not found. Create it first.")
        return
    print(f"Campus Cafe Order Desk - {len(menu)} items loaded")

    while True:
        command = input("\nmenu / order / history / report / quit: ").strip().lower()
        if command == "menu":
            show_menu(menu)
        elif command == "order":
            take_order(menu)
        elif command == "history":
            show_history()
        elif command == "report":
            make_report(menu)
        elif command == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()

