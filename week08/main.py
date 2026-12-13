from cafe import CATEGORIES, Order
from storage import append_order, load_menu, load_orders, save_menu, write_report


def show_menu(menu):
    for item in menu.values():
        print(item)


def take_order(menu):
    customer = input("Customer name: ").strip()
    if not customer:
        print("Customer name cannot be empty.")
        return

    orders = load_orders()
    order_id = len(orders) + 1
    order = Order(order_id, customer)

    while True:
        code = input("Item code (or done): ").strip().upper()
        if code == "DONE":
            break

        if code not in menu:
            print("Unknown code.")
            continue

        qty_text = input("Quantity: ").strip()
        try:
            quantity = int(qty_text)
        except ValueError:
            print("Enter a whole number.")
            continue

        if quantity < 1:
            print("Quantity must be at least 1.")
            continue

        item = menu[code]
        if not order.add(item, quantity):
            print(f"Not enough stock. Available: {item.stock}")
            continue

        print(f"Added: {quantity} x {item.name}")

    if not order.lines:
        print("Order cancelled (no items).")
        return

    print(order.receipt())
    append_order(order)
    save_menu(menu)


def show_history():
    orders = load_orders()
    if not orders:
        print("No orders yet.")
        return

    for order_id, customer, items, total in orders:
        total_items = sum(items.values())
        print(f"{order_id} | {customer} | {total_items} items | {total:.2f} TRY")


def generate_report(menu):
    orders = load_orders()
    num_orders = len(orders)
    revenue = sum(order[3] for order in orders)
    average_order = revenue / num_orders if num_orders > 0 else 0.0

    product_totals = {}
    category_totals = {cat: 0 for cat in CATEGORIES}

    for _, _, items, _ in orders:
        for code, qty in items.items():
            product_totals[code] = product_totals.get(code, 0) + qty
            if code in menu:
                cat = menu[code].category
                category_totals[cat] = category_totals.get(cat, 0) + qty

    if product_totals:
        best_code = max(product_totals, key=lambda c: product_totals[c])
        best_name = menu[best_code].name if best_code in menu else best_code
        best_seller = f"{best_name} ({product_totals[best_code]})"
    else:
        best_seller = "none"

    low_stock_items = [
        f"{item.name} ({item.stock})" for item in menu.values() if item.stock < 5
    ]
    low_stock_text = ", ".join(low_stock_items) if low_stock_items else "none"

    lines = [
        f"Orders: {num_orders}",
        f"Revenue: {revenue:.2f} TRY",
        f"Average order: {average_order:.2f} TRY",
        f"Best seller: {best_seller}",
        "Items sold by category:",
    ]
    for cat in CATEGORIES:
        lines.append(f"  {cat}: {category_totals[cat]}")
    lines.append(f"Low stock: {low_stock_text}")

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
            generate_report(menu)
        elif command == "quit":
            print("Goodbye.")
            break
        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()

