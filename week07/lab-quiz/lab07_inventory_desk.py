
class InventoryDesk:
    def __init__(self, name, price, stock):
        self.products = {"P101": {"name": name, "price": price, "stock": stock}}
        self.sales = 0

    def add_product(self, code, name, price, stock):
        self.products[code.upper()] = {"name": name, "price": price, "stock": stock}

    def show_stock(self):
        for code, product in self.products.items():
            print(code, product["name"], "Stock:", product["stock"])

    def sell(self, code, qty):
        product = self.products.get(code.upper())
        if not product or qty <= 0 or qty > product["stock"]:
            print("Invalid sale")
            return
        product["stock"] -= qty
        self.sales += product["price"] * qty
        print("Sold:", code.upper(), qty)

    def restock(self, code, qty):
        product = self.products.get(code.upper())
        if not product or qty <= 0:
            print("Invalid restock")
            return
        product["stock"] += qty
        print("Restocked:", code.upper(), product["stock"])

    def report(self):
        total_value = sum(product["price"] * product["stock"] for product in self.products.values())
        for code, product in self.products.items():
            print(code, product["name"], "Price:", product["price"], "Stock:", product["stock"])
        print("Inventory Value:", total_value, "| Sales:", self.sales)


desk = InventoryDesk("Notebook", 45, 18)
desk.add_product("P102", "Pen", 12.5, 40)
desk.add_product("P103", "Lamp", 320, 6)

desk.show_stock()
desk.sell("p101", 2)
desk.restock("P103", 5)
desk.report()
