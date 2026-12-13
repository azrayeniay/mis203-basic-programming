"""Reading and writing the text files."""

from pathlib import Path

from cafe import CATEGORIES, MenuItem

DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}
    with open(MENU_FILE, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            line = line.strip()
            if line == "":
                continue
            parts = line.split("|")
            if len(parts) != 5 or parts[2] not in CATEGORIES:
                print(f"Skipped line {number}: {line}")
                continue
            code, name, category, price, stock = parts
            try:
                item = MenuItem(code.upper(), name, category, float(price), int(stock))
            except ValueError:
                print(f"Skipped line {number}: {line}")
                continue
            menu[item.code] = item
    return menu


def save_menu(menu):
    with open(MENU_FILE, "w", encoding="utf-8") as file:
        for item in menu.values():
            file.write(item.to_line() + "\n")


def append_order(order):
    with open(ORDERS_FILE, "a", encoding="utf-8") as file:
        file.write(order.to_line() + "\n")


def load_orders():
    orders = []
    if not ORDERS_FILE.exists():
        return orders
    with open(ORDERS_FILE, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line == "":
                continue
            order_id, customer, pairs, total = line.split("|")
            items = {}
            for pair in pairs.split(","):
                code, quantity = pair.split(":")
                items[code] = int(quantity)
            orders.append((int(order_id), customer, items, float(total)))
    return orders


def write_report(lines):
    with open(REPORT_FILE, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")

