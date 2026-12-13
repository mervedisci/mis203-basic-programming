from pathlib import Path

from cafe import CATEGORIES, MenuItem

DATA = Path(__file__).resolve().parent / "data"


def load_menu():
    menu_file = DATA / "menu.txt"
    menu = {}
    with open(menu_file, "r", encoding="utf-8") as file:
        for line_number, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if not line:
                continue

            parts = line.split("|")
            if len(parts) != 5:
                print(f"Skipped line {line_number}: {line}")
                continue

            code, name, category, price_text, stock_text = [p.strip() for p in parts]
            code = code.upper()
            category = category.lower()

            if category not in CATEGORIES:
                print(f"Skipped line {line_number}: {line}")
                continue

            try:
                price = float(price_text)
                stock = int(stock_text)
            except ValueError:
                print(f"Skipped line {line_number}: {line}")
                continue

            if price < 0 or stock < 0 or not code or not name:
                print(f"Skipped line {line_number}: {line}")
                continue

            menu[code] = MenuItem(code, name, category, price, stock)
    return menu


def save_menu(menu):
    DATA.mkdir(parents=True, exist_ok=True)
    menu_file = DATA / "menu.txt"
    with open(menu_file, "w", encoding="utf-8") as file:
        for item in menu.values():
            file.writelines(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(parents=True, exist_ok=True)
    orders_file = DATA / "orders.txt"
    with open(orders_file, "a", encoding="utf-8") as file:
        file.write(order.to_line() + "\n")


def load_orders():
    orders_file = DATA / "orders.txt"
    if not orders_file.exists():
        return []

    orders = []
    with open(orders_file, "r", encoding="utf-8") as file:
        for raw_line in file:
            line = raw_line.strip()
            if not line:
                continue
            parts = line.split("|")
            if len(parts) != 4:
                continue
            order_id_text, customer, items_text, total_text = parts
            items = {}
            if items_text:
                for pair in items_text.split(","):
                    code, qty_text = pair.split(":")
                    code = code.upper()
                    items[code] = items.get(code, 0) + int(qty_text)
            orders.append((int(order_id_text), customer, items, float(total_text)))
    return orders


def write_report(lines):
    DATA.mkdir(parents=True, exist_ok=True)
    report_file = DATA / "report.txt"
    with open(report_file, "w", encoding="utf-8") as file:
        for line in lines:
            file.writelines(line + "\n")

